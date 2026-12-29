"""Owned-region replacement, recoverable transactional writes, and crash recovery."""

from __future__ import annotations

import json
import os
import shutil
import uuid
from pathlib import Path, PurePosixPath
from typing import Any, Callable

from .contracts import (
    CheckRecord,
    Finding,
    OperationResult,
    PendingWrite,
    is_safe_relative_path,
    project_path,
)
from .registry import sha256_bytes, sha256_file

DOCS_ROOT_REL = "docs/morpho"
TRANSACTIONS_REL = "docs/morpho/.transactions"


def _norm_rel(path_str: str) -> str:
    return PurePosixPath(path_str.replace("\\", "/")).as_posix()


def _safe_evidence_path(path_str: str) -> str:
    if is_safe_relative_path(path_str):
        return _norm_rel(path_str)
    return "<rejected-path>"


def _make_finding(
    idx: int,
    rule_id: str,
    path_str: str,
    expected: str,
    observed: str,
    remedy: str,
) -> Finding:
    safe_path = _safe_evidence_path(path_str)
    return {
        "id": f"TX-{idx:03d}",
        "ruleId": rule_id,
        "authority": "plugin-policy",
        "artifact": safe_path if not safe_path.startswith("<") else None,
        "layer": None,
        "severity": "high",
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Inspect transactional write target {path_str!r}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": safe_path,
                "location": "$",
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def _make_check(
    rule_id: str,
    status: str,
    path_str: str,
    detail: str,
) -> CheckRecord:
    return {
        "ruleId": rule_id,
        "method": "static",
        "status": status,  # type: ignore[typeddict-item]
        "evidence": [
            {
                "path": _safe_evidence_path(path_str),
                "location": "$",
                "detail": detail,
            }
        ],
    }


import time

def _atomic_write_bytes(dest: Path, data: bytes) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    tmp_name = f".{dest.name}.{uuid.uuid4().hex[:8]}.tmp"
    tmp_path = dest.parent / tmp_name
    try:
        with tmp_path.open("wb") as staged:
            staged.write(data)
            staged.flush()
            os.fsync(staged.fileno())
        for attempt in range(5):
            try:
                os.replace(tmp_path, dest)
                break
            except PermissionError:
                if attempt == 4:
                    raise
                time.sleep(0.02 * (attempt + 1))
    except Exception:
        if tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        raise


def _write_journal(journal_path: Path, journal: dict[str, Any]) -> None:
    payload = (json.dumps(journal, indent=2, sort_keys=True) + "\n").encode("utf-8")
    _atomic_write_bytes(journal_path, payload)


def _cleanup_tx_dir(docs_root: Path, tx_dir: Path) -> None:
    if tx_dir.exists():
        shutil.rmtree(tx_dir, ignore_errors=True)
    tx_root = docs_root / ".transactions"
    if tx_root.is_dir():
        try:
            next(tx_root.iterdir())
        except StopIteration:
            try:
                tx_root.rmdir()
            except OSError:
                pass


def extract_owned_region(content: str, markers: tuple[str, str]) -> tuple[int, int]:
    """Return `(inner_start, inner_end)` indices between exact start and end markers.

    Fails closed (raises ValueError) if either marker is missing, duplicated,
    empty, identical, or if end precedes start.
    """
    if not isinstance(markers, tuple) or len(markers) != 2:
        raise ValueError("markers must be a (start_marker, end_marker) tuple.")
    start_marker, end_marker = markers
    if not isinstance(start_marker, str) or not isinstance(end_marker, str):
        raise ValueError("Owner markers must be strings.")
    if not start_marker or not end_marker or start_marker == end_marker:
        raise ValueError("Owner markers must be distinct non-empty strings.")

    start_count = content.count(start_marker)
    end_count = content.count(end_marker)
    if start_count == 0 or end_count == 0:
        raise ValueError(
            f"Missing owner marker(s): start_count={start_count}, end_count={end_count}."
        )
    if start_count > 1 or end_count > 1:
        raise ValueError(
            f"Duplicate owner marker(s): start_count={start_count}, end_count={end_count}."
        )

    start_idx = content.index(start_marker)
    end_idx = content.index(end_marker)
    inner_start = start_idx + len(start_marker)
    if end_idx < inner_start:
        raise ValueError("End owner marker precedes start owner marker.")

    return inner_start, end_idx


def replace_owned_region(
    existing: bytes,
    new_content: bytes,
    markers: tuple[str, str],
) -> bytes:
    """Replace only the bytes between `markers[0]` and `markers[1]`, failing closed."""
    try:
        existing_text = existing.decode("utf-8")
        new_text = new_content.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ValueError(f"Owned-region files must be valid UTF-8: {exc}") from exc

    inner_start, inner_end = extract_owned_region(existing_text, markers)
    start_marker, end_marker = markers

    if start_marker in new_text or end_marker in new_text:
        new_start, new_end = extract_owned_region(new_text, markers)
        replacement_text = new_text[new_start:new_end]
    else:
        replacement_text = new_text

    updated_text = existing_text[:inner_start] + replacement_text + existing_text[inner_end:]
    return updated_text.encode("utf-8")


def _validate_docs_target(workdir: Path, docs_root: Path, raw_path: str) -> tuple[str, Path]:
    """Validate that `raw_path` is strictly contained within `workdir/docs/morpho/`."""
    dest = project_path(workdir, raw_path)
    rel_norm = _norm_rel(raw_path)
    try:
        rel_to_docs = dest.relative_to(docs_root)
    except ValueError as exc:
        raise ValueError(
            f"Write path {raw_path!r} is outside engine-owned {DOCS_ROOT_REL}/"
        ) from exc
    if not rel_to_docs.parts or rel_to_docs.parts[0] == ".transactions":
        raise ValueError(
            f"Write path {raw_path!r} targets reserved directory inside {DOCS_ROOT_REL}/"
        )
    return rel_norm, dest


def _rollback_entries(
    workdir: Path,
    tx_dir: Path,
    written_entries: list[dict[str, Any]],
) -> tuple[list[str], list[str], list[Finding]]:
    """Roll back written entries whose current bytes still match engine postimage.

    Never clobbers files externally modified after the engine wrote them.
    Returns `(rolled_back_paths, unresolved_conflicts, findings)`.
    """
    rolled_back: list[str] = []
    unresolved: list[str] = []
    findings: list[Finding] = []

    for entry in reversed(written_entries):
        rel_path = entry["path"]
        dest = project_path(workdir, rel_path)
        post_sha = entry["postimageSha256"]

        if dest.is_file() and sha256_file(dest) == post_sha:
            if entry["existed"]:
                preimage_path = tx_dir / entry["preimageFile"]
                preimage_bytes = preimage_path.read_bytes()
                _atomic_write_bytes(dest, preimage_bytes)
            else:
                dest.unlink()
            rolled_back.append(rel_path)
        else:
            unresolved.append(f"concurrent-edit-during-rollback:{rel_path}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    "D29",
                    rel_path,
                    f"postimage sha256 {post_sha}",
                    "externally modified or removed after write",
                    "Inspect concurrent external changes manually before retrying.",
                )
            )

    return rolled_back, unresolved, findings


def commit_writes(
    workdir: Path,
    writes: list[PendingWrite],
    *,
    write_hook: Callable[[str, Path, int], None] | None = None,
) -> OperationResult:
    """Atomically stage, verify, and commit engine-owned documentation writes."""
    docs_root = project_path(workdir, DOCS_ROOT_REL)

    if not writes:
        return {
            "status": "applied",
            "changedPaths": [],
            "findings": [],
            "checks": [
                _make_check("D29", "passed", DOCS_ROOT_REL, "No pending writes to commit.")
            ],
            "affectedConsumers": [],
            "unresolved": [],
        }

    # Phase 1: Containment, ownership marker, and initial preimage validation (read-only)
    prepared: list[dict[str, Any]] = []
    seen_paths: set[str] = set()
    findings: list[Finding] = []
    unresolved: list[str] = []

    for idx, write in enumerate(writes):
        raw_path = write["path"]
        try:
            rel_path, dest = _validate_docs_target(workdir, docs_root, raw_path)
        except ValueError as exc:
            unresolved.append(f"containment-violation:{raw_path}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    "D32",
                    raw_path,
                    f"project-relative path inside {DOCS_ROOT_REL}/",
                    str(exc),
                    f"Restrict engine writes strictly to {DOCS_ROOT_REL}/.",
                )
            )
            continue

        if rel_path in seen_paths:
            unresolved.append(f"duplicate-target:{rel_path}")
            findings.append(
                _make_finding(
                    len(findings) + 1,
                    "D29",
                    rel_path,
                    "unique destination path per transaction",
                    f"duplicate write for {rel_path}",
                    "Deduplicate writes before committing.",
                )
            )
            continue
        seen_paths.add(rel_path)

        existed = dest.is_file()
        expected_sha = write.get("expectedSha256")
        markers = write.get("ownerMarkers")

        if existed and write.get("expectedAbsent", False):
            unresolved.append(f"unexpected-file:{rel_path}")
            findings.append(_make_finding(len(findings) + 1, "D29", rel_path,
                "target absent at transaction start", "target now exists",
                "Reload the project before applying changes."))
            continue

        if existed:
            existing_bytes = dest.read_bytes()
            current_sha = sha256_bytes(existing_bytes)
            if expected_sha is not None and current_sha != expected_sha:
                unresolved.append(f"concurrent-edit:{rel_path}")
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        "D29",
                        rel_path,
                        f"expectedSha256 {expected_sha}",
                        f"observed sha256 {current_sha}",
                        "Reload the file before re-applying engine changes.",
                    )
                )
                continue
            if markers is not None:
                try:
                    final_bytes = replace_owned_region(existing_bytes, write["content"], markers)
                except ValueError as exc:
                    unresolved.append(f"invalid-owner-markers:{rel_path}")
                    findings.append(
                        _make_finding(
                            len(findings) + 1,
                            "D29",
                            rel_path,
                            "valid unique owner markers",
                            str(exc),
                            "Restore exact start/end owner markers before updating.",
                        )
                    )
                    continue
            else:
                final_bytes = write["content"]
        else:
            if expected_sha is not None:
                unresolved.append(f"missing-expected-file:{rel_path}")
                findings.append(
                    _make_finding(
                        len(findings) + 1,
                        "D29",
                        rel_path,
                        f"existing file with sha256 {expected_sha}",
                        "file does not exist",
                        "Verify destination state before committing.",
                    )
                )
                continue
            existing_bytes = None
            current_sha = None
            final_bytes = write["content"]

        prepared.append(
            {
                "index": idx,
                "path": rel_path,
                "dest": dest,
                "existed": existed,
                "expectedSha256": expected_sha,
                "preimageBytes": existing_bytes,
                "preimageSha256": current_sha,
                "finalBytes": final_bytes,
                "postimageSha256": sha256_bytes(final_bytes),
            }
        )

    if unresolved:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": findings,
            "checks": [
                _make_check(
                    "D29",
                    "failed",
                    DOCS_ROOT_REL,
                    f"Pre-commit validation blocked transaction ({len(unresolved)} issue(s)).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": unresolved,
        }

    # Phase 2: Stage preimages, staged postimages, and transaction journal
    tx_id = uuid.uuid4().hex[:16]
    tx_dir = docs_root / ".transactions" / tx_id
    preimages_dir = tx_dir / "preimages"
    staged_dir = tx_dir / "staged"
    preimages_dir.mkdir(parents=True, exist_ok=True)
    staged_dir.mkdir(parents=True, exist_ok=True)

    journal_entries: list[dict[str, Any]] = []
    for item in prepared:
        i = item["index"]
        preimage_rel: str | None = None
        if item["existed"] and item["preimageBytes"] is not None:
            preimage_rel = f"preimages/{i}.bin"
            _atomic_write_bytes(tx_dir / preimage_rel, item["preimageBytes"])

        staged_rel = f"staged/{i}.bin"
        _atomic_write_bytes(tx_dir / staged_rel, item["finalBytes"])

        journal_entries.append(
            {
                "index": i,
                "path": item["path"],
                "existed": item["existed"],
                "expectedSha256": item["expectedSha256"],
                "preimageSha256": item["preimageSha256"],
                "preimageFile": preimage_rel,
                "stagedFile": staged_rel,
                "postimageSha256": item["postimageSha256"],
                "written": False,
            }
        )

    journal_path = tx_dir / "journal.json"
    journal: dict[str, Any] = {
        "transactionId": tx_id,
        "status": "committing",
        "entries": journal_entries,
    }
    _write_journal(journal_path, journal)

    # Phase 3: Re-check each destination and commit atomically
    written_entries: list[dict[str, Any]] = []
    abort_reason: str | None = None
    abort_finding: Finding | None = None

    for item, entry in zip(prepared, journal_entries):
        rel_path = item["path"]
        dest = item["dest"]
        i = item["index"]

        try:
            if write_hook is not None:
                write_hook(rel_path, dest, i)

            # Re-check destination against preimage/expected SHA-256 right before replace
            if entry["existed"]:
                if not dest.is_file():
                    abort_reason = f"concurrent-delete:{rel_path}"
                    abort_finding = _make_finding(
                        1,
                        "D29",
                        rel_path,
                        f"preimage sha256 {entry['preimageSha256']}",
                        "destination deleted concurrently after staging",
                        "Inspect external deletion and retry.",
                    )
                    break
                live_sha = sha256_file(dest)
                if live_sha != entry["preimageSha256"]:
                    abort_reason = f"concurrent-edit:{rel_path}"
                    abort_finding = _make_finding(
                        1,
                        "D29",
                        rel_path,
                        f"preimage sha256 {entry['preimageSha256']}",
                        f"concurrently modified sha256 {live_sha}",
                        "Reload the externally edited file before re-applying changes.",
                    )
                    break
            else:
                if dest.exists():
                    abort_reason = f"concurrent-create:{rel_path}"
                    abort_finding = _make_finding(
                        1,
                        "D29",
                        rel_path,
                        "absent destination prior to create",
                        "destination created concurrently after staging",
                        "Inspect the concurrently created file before retrying.",
                    )
                    break

            # Persist intent before replacing the destination. Recovery can compare
            # the current bytes to preimage/postimage if a process dies mid-write.
            entry["writeStarted"] = True
            _write_journal(journal_path, journal)
            staged_bytes = (tx_dir / entry["stagedFile"]).read_bytes()
            _atomic_write_bytes(dest, staged_bytes)
            written_entries.append(entry)
            entry["written"] = True
            _write_journal(journal_path, journal)
        except Exception as exc:
            abort_reason = f"write-failure:{rel_path}:{exc}"
            abort_finding = _make_finding(
                1,
                "D29",
                rel_path,
                "atomic destination write to succeed",
                f"write failed: {exc}",
                "Inspect filesystem error; previously written files have been rolled back.",
            )
            break

    if abort_reason is not None:
        _, rb_unresolved, rb_findings = _rollback_entries(workdir, tx_dir, written_entries)
        all_unresolved = [abort_reason, *rb_unresolved]
        all_findings = ([abort_finding] if abort_finding else []) + rb_findings

        if not rb_unresolved:
            _cleanup_tx_dir(docs_root, tx_dir)
        else:
            journal["status"] = "recovery_blocked"
            _write_journal(journal_path, journal)

        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": all_findings,
            "checks": [
                _make_check(
                    "D29",
                    "failed",
                    DOCS_ROOT_REL,
                    f"Transaction {tx_id} aborted and rolled back: {abort_reason}",
                )
            ],
            "affectedConsumers": [],
            "unresolved": all_unresolved,
        }

    # Phase 4: Mark committed and clean up transaction journal
    journal["status"] = "committed"
    try:
        _write_journal(journal_path, journal)
    except Exception as exc:
        # If the committed marker was actually installed, recovery must keep
        # the postimages. Otherwise the durable committing journal can recover
        # the preimages, including if this rollback is itself interrupted.
        try:
            on_disk = json.loads(journal_path.read_text(encoding="utf-8"))
        except (OSError, UnicodeDecodeError, json.JSONDecodeError):
            on_disk = {}
        if on_disk.get("status") == "committed":
            _cleanup_tx_dir(docs_root, tx_dir)
        elif on_disk.get("status") == "committing":
            _, conflicts, rollback_findings = _rollback_entries(workdir, tx_dir, written_entries)
            if not conflicts:
                _cleanup_tx_dir(docs_root, tx_dir)
            return {"status": "blocked", "changedPaths": [], "findings": rollback_findings,
                    "checks": [_make_check("D29", "failed", DOCS_ROOT_REL, str(exc))],
                    "affectedConsumers": [], "unresolved": ["commit-journal-failure", *conflicts]}
        else:
            return {"status": "blocked", "changedPaths": [e["path"] for e in written_entries],
                    "findings": [], "checks": [_make_check("D29", "failed", DOCS_ROOT_REL, str(exc))],
                    "affectedConsumers": [], "unresolved": ["commit-journal-state-unknown"]}
    _cleanup_tx_dir(docs_root, tx_dir)

    changed_paths = [entry["path"] for entry in journal_entries]
    return {
        "status": "applied",
        "changedPaths": changed_paths,
        "findings": [],
        "checks": [
            _make_check(
                "D29",
                "passed",
                changed_paths[0],
                f"Committed {len(changed_paths)} engine-owned file(s) atomically.",
            )
        ],
        "affectedConsumers": [],
        "unresolved": [],
    }


def recover_transaction(workdir: Path, transaction_id: str) -> OperationResult:
    """Recover an interrupted transaction journal without clobbering external edits."""
    if (
        not isinstance(transaction_id, str)
        or not transaction_id
        or "/" in transaction_id
        or "\\" in transaction_id
        or ".." in transaction_id
    ):
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [
                _make_finding(
                    1,
                    "D32",
                    "<invalid-tx-id>",
                    "safe single-segment transaction ID",
                    repr(transaction_id),
                    "Supply a valid transaction ID from docs/morpho/.transactions/.",
                )
            ],
            "checks": [
                _make_check("D29", "failed", DOCS_ROOT_REL, "Invalid transaction ID rejected.")
            ],
            "affectedConsumers": [],
            "unresolved": [f"invalid-transaction-id:{transaction_id}"],
        }

    docs_root = project_path(workdir, DOCS_ROOT_REL)
    journal_rel = f"{TRANSACTIONS_REL}/{transaction_id}/journal.json"
    journal_path = project_path(workdir, journal_rel)
    tx_dir = journal_path.parent

    if not journal_path.is_file():
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [
                _make_finding(
                    1,
                    "D29",
                    journal_rel,
                    "existing transaction journal.json",
                    "journal file not found",
                    "Verify transaction ID before attempting recovery.",
                )
            ],
            "checks": [
                _make_check("D29", "failed", journal_rel, "Transaction journal not found.")
            ],
            "affectedConsumers": [],
            "unresolved": [f"missing-journal:{transaction_id}"],
        }

    try:
        journal = json.loads(journal_path.read_text(encoding="utf-8"))
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        return {
            "status": "blocked",
            "changedPaths": [],
            "findings": [
                _make_finding(
                    1,
                    "D29",
                    journal_rel,
                    "valid JSON transaction journal",
                    f"malformed journal: {exc}",
                    "Inspect the corrupted transaction journal manually.",
                )
            ],
            "checks": [
                _make_check("D29", "failed", journal_rel, "Malformed transaction journal.")
            ],
            "affectedConsumers": [],
            "unresolved": [f"corrupt-journal:{transaction_id}"],
        }

    if journal.get("status") == "committed":
        _cleanup_tx_dir(docs_root, tx_dir)
        return {"status": "applied", "changedPaths": [], "findings": [], "checks": [],
                "affectedConsumers": [], "unresolved": []}

    written_entries = []
    for entry in journal.get("entries", []):
        if not isinstance(entry, dict) or not (entry.get("written") or entry.get("writeStarted")):
            continue
        dest = project_path(workdir, entry["path"])
        # An intent may have been journaled before replacement, or a previous
        # recovery may already have restored it. Neither requires a write.
        if entry.get("existed") and dest.is_file() and sha256_file(dest) == entry.get("preimageSha256"):
            continue
        if not entry.get("existed") and not dest.exists():
            continue
        written_entries.append(entry)
    rolled_back, unresolved, findings = _rollback_entries(workdir, tx_dir, written_entries)

    if unresolved:
        journal["status"] = "recovery_blocked"
        _write_journal(journal_path, journal)
        return {
            "status": "blocked",
            "changedPaths": rolled_back,
            "findings": findings,
            "checks": [
                _make_check(
                    "D29",
                    "failed",
                    journal_rel,
                    f"Recovery skipped {len(unresolved)} externally modified file(s).",
                )
            ],
            "affectedConsumers": [],
            "unresolved": unresolved,
        }

    _cleanup_tx_dir(docs_root, tx_dir)
    return {
        "status": "applied",
        "changedPaths": rolled_back,
        "findings": [],
        "checks": [
            _make_check(
                "D29",
                "passed",
                DOCS_ROOT_REL,
                f"Recovered transaction {transaction_id}; restored {len(rolled_back)} file(s).",
            )
        ],
        "affectedConsumers": [],
        "unresolved": [],
    }
