"""Shared data contracts, path containment, and record validation."""

from __future__ import annotations

import re
from pathlib import Path, PurePosixPath, PureWindowsPath
from typing import Any, Literal, NotRequired, TypedDict


class EvidenceRecord(TypedDict):
    path: str
    location: str
    detail: str


class Finding(TypedDict):
    id: str
    ruleId: str
    authority: str
    artifact: str | None
    layer: str | None
    severity: Literal["high", "medium", "low", "info"]
    expected: str
    observed: str
    remedy: str
    reproduction: list[str]
    verification: Literal["passed", "failed", "unverified", "not-applicable"]
    classification: Literal["defect", "non-defect", "recommendation", "unknown", "not-applicable"]
    evidence: list[EvidenceRecord]


class CheckRecord(TypedDict):
    ruleId: str
    method: Literal["static", "browser", "manual", "native"]
    status: Literal["passed", "failed", "unverified", "not-applicable"]
    evidence: list[EvidenceRecord]


class OperationResult(TypedDict):
    status: Literal["applied", "reported", "blocked"]
    changedPaths: list[str]
    findings: list[Finding]
    checks: list[CheckRecord]
    affectedConsumers: list[str]
    unresolved: list[str]


class PendingWrite(TypedDict):
    path: str
    content: bytes
    expectedSha256: str | None
    ownerMarkers: tuple[str, str] | None
    expectedAbsent: NotRequired[bool]


class ArtifactRecord(TypedDict):
    id: str
    kind: str
    path: str
    sha256: str
    environment: Literal["web", "android", "ios"] | None
    layers: list[str]
    dependencies: list[str]
    systemRevision: int | None
    verification: Literal["current", "stale", "unverified", "blocked"]


class LayerState(TypedDict):
    status: Literal["missing", "draft", "current", "omitted"]
    dependsOn: list[str]
    revision: int


class Registry(TypedDict):
    schemaVersion: str
    ruleRevision: str
    systemRevision: int
    systemState: Literal["adopted", "partial", "complete"]
    layers: dict[str, LayerState]
    artifacts: dict[str, ArtifactRecord]
    consumers: dict[str, ArtifactRecord]


class PrototypeRequest(TypedDict):
    name: str
    environment: Literal["web", "android", "ios"]
    environmentEvidence: str
    systemRevision: int
    purpose: str
    actors: list[str]
    scenarios: list[str]
    stateTransitions: list[str]
    componentDependencies: list[str]


class BehaviorAdjudication(TypedDict):
    reviewer: str
    decision: Literal["pass", "fail"]
    notes: str


class BehaviorRun(TypedDict, total=False):
    runId: str
    timestamp: str
    sourceSha256: str
    responseSha256: str
    passed: bool
    controlPassDocumented: bool
    adjudication: BehaviorAdjudication


class BehaviorEvidence(TypedDict):
    schemaVersion: str
    skill: str
    anchorScenarioId: str
    baselineRuns: list[BehaviorRun]
    guidedRuns: list[BehaviorRun]


VALID_AUTHORITIES = frozenset(
    {"WCAG", "APCA", "DTCG", "platform-guidance", "plugin-policy", "heuristic"}
)
VALID_SEVERITIES = frozenset({"high", "medium", "low", "info"})
VALID_VERIFICATIONS = frozenset({"passed", "failed", "unverified", "not-applicable"})
VALID_CLASSIFICATIONS = frozenset(
    {"defect", "non-defect", "recommendation", "unknown", "not-applicable"}
)
VALID_CHECK_METHODS = frozenset({"static", "browser", "manual", "native"})
VALID_OPERATION_STATUSES = frozenset({"applied", "reported", "blocked"})
VALID_ENVIRONMENTS = frozenset({"web", "android", "ios"})
VALID_ARTIFACT_VERIFICATIONS = frozenset({"current", "stale", "unverified", "blocked"})
VALID_SYSTEM_STATES = frozenset({"adopted", "partial", "complete"})
VALID_LAYER_STATUSES = frozenset({"missing", "draft", "current", "omitted"})

_SEMVER_RE = re.compile(
    r"^(0|[1-9]\d*)\.(0|[1-9]\d*)\.(0|[1-9]\d*)"
    r"(?:-[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?"
    r"(?:\+[0-9A-Za-z-]+(?:\.[0-9A-Za-z-]+)*)?$"
)
_SHA256_RE = re.compile(r"^[a-f0-9]{64}$")
_ARTIFACT_ID_RE = re.compile(r"^[a-z][a-z0-9-]*:[a-z0-9][a-z0-9-]*$")
_SLUG_RE = re.compile(r"^[a-z0-9][a-z0-9-]*$")
_DRIVE_RE = re.compile(r"^[A-Za-z]:")


def _is_int(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)


def is_safe_relative_path(relative: str) -> bool:
    """Return True if `relative` is a non-empty, non-escaping, project-relative path."""
    if not isinstance(relative, str) or not relative or "\x00" in relative:
        return False
    if relative.startswith(("/", "\\")) or _DRIVE_RE.match(relative):
        return False
    win_path = PureWindowsPath(relative)
    if win_path.is_absolute() or win_path.drive or win_path.root:
        return False
    posix_path = PurePosixPath(relative.replace("\\", "/"))
    if posix_path.is_absolute():
        return False
    if any(part == ".." for part in posix_path.parts):
        return False
    if any(part == ".." for part in win_path.parts):
        return False
    return True


def project_path(workdir: Path, relative: str) -> Path:
    """Resolve `relative` strictly within `workdir`, raising ValueError on escape."""
    if not is_safe_relative_path(relative):
        raise ValueError(f"Unsafe or non-relative path rejected: {relative!r}")
    base = Path(workdir).resolve()
    normalized_parts = PurePosixPath(relative.replace("\\", "/")).parts
    candidate = base.joinpath(*normalized_parts).resolve()
    try:
        candidate.relative_to(base)
    except ValueError as exc:
        raise ValueError(f"Resolved path escapes workdir: {relative!r}") from exc
    return candidate


def _defect(
    idx: int,
    rule_id: str,
    location: str,
    expected: str,
    observed: str,
    remedy: str,
    artifact: str | None = None,
) -> Finding:
    return {
        "id": f"CONTRACT-{idx:03d}",
        "ruleId": rule_id,
        "authority": "plugin-policy",
        "artifact": artifact,
        "layer": None,
        "severity": "high",
        "expected": expected,
        "observed": observed,
        "remedy": remedy,
        "reproduction": [f"Validate contract record at {location}"],
        "verification": "failed",
        "classification": "defect",
        "evidence": [
            {
                "path": artifact or "<in-memory>",
                "location": location,
                "detail": f"Expected {expected}; observed {observed}",
            }
        ],
    }


def _validate_evidence_list(items: Any, location: str, findings: list[Finding]) -> None:
    if not isinstance(items, list):
        findings.append(
            _defect(
                len(findings) + 1,
                "D32",
                location,
                "list[EvidenceRecord]",
                type(items).__name__,
                "Provide a list of EvidenceRecord objects.",
            )
        )
        return
    for i, rec in enumerate(items):
        rec_loc = f"{location}[{i}]"
        if not isinstance(rec, dict):
            findings.append(
                _defect(
                    len(findings) + 1,
                    "D32",
                    rec_loc,
                    "EvidenceRecord object",
                    type(rec).__name__,
                    "Provide an EvidenceRecord dict with path, location, and detail.",
                )
            )
            continue
        for key in ("path", "location", "detail"):
            if key not in rec or not isinstance(rec[key], str):
                findings.append(
                    _defect(
                        len(findings) + 1,
                        "D32",
                        f"{rec_loc}.{key}",
                        "str",
                        repr(rec.get(key)),
                        f"Set {key} to a string.",
                    )
                )
        if isinstance(rec.get("path"), str) and not rec["path"].startswith("<"):
            if not is_safe_relative_path(rec["path"]):
                findings.append(
                    _defect(
                        len(findings) + 1,
                        "D32",
                        f"{rec_loc}.path",
                        "project-relative path",
                        rec["path"],
                        "Use a project-relative path without '..' or drive prefixes.",
                    )
                )


def _validate_finding(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "D32", prefix, "Finding object", type(data).__name__, "Provide a Finding dict.")
        )
        return
    for key in ("id", "ruleId", "authority", "expected", "observed", "remedy"):
        if not isinstance(data.get(key), str) or (key in ("id", "ruleId", "authority") and not data.get(key)):
            findings.append(
                _defect(len(findings) + 1, "D32", f"{prefix}.{key}", "non-empty str", repr(data.get(key)), f"Provide a valid string for {key}.")
            )
    if isinstance(data.get("authority"), str) and data["authority"] not in VALID_AUTHORITIES:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.authority", f"one of {sorted(VALID_AUTHORITIES)}", data["authority"], "Use a recognized authority label.")
        )
    for opt_key in ("artifact", "layer"):
        if opt_key not in data or (data[opt_key] is not None and not isinstance(data[opt_key], str)):
            findings.append(
                _defect(len(findings) + 1, "D32", f"{prefix}.{opt_key}", "str | None", repr(data.get(opt_key)), f"Set {opt_key} to a string or null.")
            )
    if data.get("severity") not in VALID_SEVERITIES:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.severity", f"one of {sorted(VALID_SEVERITIES)}", repr(data.get("severity")), "Use a valid severity.")
        )
    if data.get("verification") not in VALID_VERIFICATIONS:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.verification", f"one of {sorted(VALID_VERIFICATIONS)}", repr(data.get("verification")), "Use a valid verification status.")
        )
    if data.get("classification") not in VALID_CLASSIFICATIONS:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.classification", f"one of {sorted(VALID_CLASSIFICATIONS)}", repr(data.get("classification")), "Use a valid classification.")
        )
    repro = data.get("reproduction")
    if not isinstance(repro, list) or not all(isinstance(s, str) for s in repro):
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.reproduction", "list[str]", repr(repro), "Provide reproduction steps as list[str].")
        )
    _validate_evidence_list(data.get("evidence"), f"{prefix}.evidence", findings)


def _validate_check(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "D32", prefix, "CheckRecord object", type(data).__name__, "Provide a CheckRecord dict.")
        )
        return
    if not isinstance(data.get("ruleId"), str) or not data.get("ruleId"):
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.ruleId", "non-empty str", repr(data.get("ruleId")), "Provide a ruleId string.")
        )
    if data.get("method") not in VALID_CHECK_METHODS:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.method", f"one of {sorted(VALID_CHECK_METHODS)}", repr(data.get("method")), "Use a valid check method.")
        )
    if data.get("status") not in VALID_VERIFICATIONS:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.status", f"one of {sorted(VALID_VERIFICATIONS)}", repr(data.get("status")), "Use a valid check status.")
        )
    _validate_evidence_list(data.get("evidence"), f"{prefix}.evidence", findings)


def _validate_operation(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "D32", prefix, "OperationResult object", type(data).__name__, "Provide an OperationResult dict.")
        )
        return
    status = data.get("status")
    if status not in VALID_OPERATION_STATUSES:
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.status", f"one of {sorted(VALID_OPERATION_STATUSES)}", repr(status), "Use applied, reported, or blocked.")
        )
    changed = data.get("changedPaths")
    if not isinstance(changed, list) or not all(isinstance(p, str) and is_safe_relative_path(p) for p in changed):
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.changedPaths", "list[project-relative str]", repr(changed), "Provide project-relative changedPaths.")
        )
    op_findings = data.get("findings")
    if not isinstance(op_findings, list):
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.findings", "list[Finding]", type(op_findings).__name__, "Provide findings list.")
        )
    else:
        for i, item in enumerate(op_findings):
            _validate_finding(item, f"{prefix}.findings[{i}]", findings)
    checks = data.get("checks")
    if not isinstance(checks, list):
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.checks", "list[CheckRecord]", type(checks).__name__, "Provide checks list.")
        )
    else:
        for i, item in enumerate(checks):
            _validate_check(item, f"{prefix}.checks[{i}]", findings)
    for key in ("affectedConsumers", "unresolved"):
        val = data.get(key)
        if not isinstance(val, list) or not all(isinstance(x, str) and x for x in val):
            findings.append(
                _defect(len(findings) + 1, "D32", f"{prefix}.{key}", "list[non-empty str]", repr(val), f"Provide {key} as list[str].")
            )
    if status == "blocked" and (not isinstance(data.get("unresolved"), list) or len(data["unresolved"]) == 0):
        findings.append(
            _defect(
                len(findings) + 1,
                "D29",
                f"{prefix}.unresolved",
                "non-empty list when status == 'blocked'",
                repr(data.get("unresolved")),
                "List unresolved finding IDs, consumer IDs, or explicit blocking reasons.",
            )
        )


def _validate_artifact(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "D32", prefix, "ArtifactRecord object", type(data).__name__, "Provide an ArtifactRecord dict.")
        )
        return
    art_id = data.get("id")
    if not isinstance(art_id, str) or not _ARTIFACT_ID_RE.match(art_id):
        findings.append(
            _defect(len(findings) + 1, "D28", f"{prefix}.id", "<kind>:<slug>", repr(art_id), "Use <kind>:<slug> format for artifact ID.")
        )
    if not isinstance(data.get("kind"), str) or not data.get("kind"):
        findings.append(
            _defect(len(findings) + 1, "D28", f"{prefix}.kind", "non-empty str", repr(data.get("kind")), "Provide artifact kind.")
        )
    path_val = data.get("path")
    if not isinstance(path_val, str) or not is_safe_relative_path(path_val):
        findings.append(
            _defect(len(findings) + 1, "D32", f"{prefix}.path", "project-relative path", repr(path_val), "Use a project-relative path that does not escape the project root.")
        )
    sha = data.get("sha256")
    if not isinstance(sha, str) or not _SHA256_RE.match(sha):
        findings.append(
            _defect(len(findings) + 1, "D24", f"{prefix}.sha256", "64-char lowercase hex sha256", repr(sha), "Provide a valid SHA-256 hex digest.")
        )
    env = data.get("environment")
    if "environment" not in data or (env is not None and env not in VALID_ENVIRONMENTS):
        findings.append(
            _defect(len(findings) + 1, "P02", f"{prefix}.environment", "web | android | ios | None", repr(env), "Set environment to web, android, ios, or null.")
        )
    for key in ("layers", "dependencies"):
        val = data.get(key)
        if not isinstance(val, list) or not all(isinstance(x, str) and x for x in val):
            findings.append(
                _defect(len(findings) + 1, "D28", f"{prefix}.{key}", "list[str]", repr(val), f"Provide {key} as list[str].")
            )
    sys_rev = data.get("systemRevision")
    if "systemRevision" not in data or (sys_rev is not None and (not _is_int(sys_rev) or sys_rev < 0)):
        findings.append(
            _defect(len(findings) + 1, "D24", f"{prefix}.systemRevision", "non-negative int | None", repr(sys_rev), "Set systemRevision to a non-negative integer or null.")
        )
    if data.get("verification") not in VALID_ARTIFACT_VERIFICATIONS:
        findings.append(
            _defect(len(findings) + 1, "D24", f"{prefix}.verification", f"one of {sorted(VALID_ARTIFACT_VERIFICATIONS)}", repr(data.get("verification")), "Use current, stale, unverified, or blocked.")
        )


def _validate_registry(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "D32", prefix, "Registry object", type(data).__name__, "Provide a Registry dict.")
        )
        return
    for ver_key in ("schemaVersion", "ruleRevision"):
        val = data.get(ver_key)
        if not isinstance(val, str) or not _SEMVER_RE.match(val):
            findings.append(
                _defect(len(findings) + 1, "D24", f"{prefix}.{ver_key}", "SemVer string", repr(val), f"Set {ver_key} to a valid SemVer string.")
            )
    sys_rev = data.get("systemRevision")
    if not _is_int(sys_rev) or sys_rev < 0:
        findings.append(
            _defect(len(findings) + 1, "D24", f"{prefix}.systemRevision", "non-negative int", repr(sys_rev), "Set systemRevision to a non-negative integer.")
        )
    if data.get("systemState") not in VALID_SYSTEM_STATES:
        findings.append(
            _defect(len(findings) + 1, "D13", f"{prefix}.systemState", f"one of {sorted(VALID_SYSTEM_STATES)}", repr(data.get("systemState")), "Use adopted, partial, or complete.")
        )
    layers = data.get("layers")
    if not isinstance(layers, dict):
        findings.append(
            _defect(len(findings) + 1, "D13", f"{prefix}.layers", "dict[str, LayerState]", type(layers).__name__, "Provide layers mapping.")
        )
    else:
        for slug, state in layers.items():
            loc = f"{prefix}.layers.{slug}"
            if not isinstance(state, dict):
                findings.append(_defect(len(findings) + 1, "D13", loc, "LayerState object", type(state).__name__, "Provide LayerState dict."))
                continue
            if state.get("status") not in VALID_LAYER_STATUSES:
                findings.append(_defect(len(findings) + 1, "D13", f"{loc}.status", f"one of {sorted(VALID_LAYER_STATUSES)}", repr(state.get("status")), "Use missing, draft, current, or omitted."))
            deps = state.get("dependsOn")
            if not isinstance(deps, list) or not all(isinstance(d, str) and d for d in deps):
                findings.append(_defect(len(findings) + 1, "D13", f"{loc}.dependsOn", "list[str]", repr(deps), "Provide dependsOn as list[str]."))
            rev = state.get("revision")
            if not _is_int(rev) or rev < 0:
                findings.append(_defect(len(findings) + 1, "D13", f"{loc}.revision", "non-negative int", repr(rev), "Provide non-negative integer revision."))
    for map_key in ("artifacts", "consumers"):
        mapping = data.get(map_key)
        if not isinstance(mapping, dict):
            findings.append(
                _defect(len(findings) + 1, "D28", f"{prefix}.{map_key}", "dict[str, ArtifactRecord]", type(mapping).__name__, f"Provide {map_key} mapping.")
            )
            continue
        for key_id, record in mapping.items():
            _validate_artifact(record, f"{prefix}.{map_key}[{key_id!r}]", findings)
            if isinstance(record, dict) and record.get("id") != key_id:
                findings.append(
                    _defect(len(findings) + 1, "D28", f"{prefix}.{map_key}[{key_id!r}].id", key_id, repr(record.get("id")), "Match map key with ArtifactRecord.id.")
                )


def _validate_prototype(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "P01", prefix, "PrototypeRequest object", type(data).__name__, "Provide a PrototypeRequest dict.")
        )
        return
    name = data.get("name")
    if not isinstance(name, str) or not _SLUG_RE.match(name):
        findings.append(_defect(len(findings) + 1, "P03", f"{prefix}.name", "kebab-case slug", repr(name), "Use a lowercase kebab-case prototype name."))
    env = data.get("environment")
    if env not in VALID_ENVIRONMENTS:
        findings.append(_defect(len(findings) + 1, "P02", f"{prefix}.environment", "web | android | ios", repr(env), "Explicitly select web, android, or ios."))
    if not isinstance(data.get("environmentEvidence"), str) or not data.get("environmentEvidence"):
        findings.append(_defect(len(findings) + 1, "P02", f"{prefix}.environmentEvidence", "non-empty str", repr(data.get("environmentEvidence")), "Record the user's explicit environment selection."))
    sys_rev = data.get("systemRevision")
    if not _is_int(sys_rev) or sys_rev < 1:
        findings.append(_defect(len(findings) + 1, "P01", f"{prefix}.systemRevision", "positive int", repr(sys_rev), "Reference a valid positive systemRevision."))
    if not isinstance(data.get("purpose"), str) or not data.get("purpose"):
        findings.append(_defect(len(findings) + 1, "P04", f"{prefix}.purpose", "non-empty str", repr(data.get("purpose")), "State the prototype purpose."))
    for list_key in ("actors", "scenarios", "stateTransitions"):
        val = data.get(list_key)
        if not isinstance(val, list) or not val or not all(isinstance(x, str) and x for x in val):
            findings.append(_defect(len(findings) + 1, "P04", f"{prefix}.{list_key}", "non-empty list[str]", repr(val), f"Provide at least one item in {list_key}."))
    comp_deps = data.get("componentDependencies")
    if not isinstance(comp_deps, list) or not all(isinstance(x, str) and x for x in comp_deps):
        findings.append(_defect(len(findings) + 1, "P04", f"{prefix}.componentDependencies", "list[str]", repr(comp_deps), "Provide componentDependencies as list[str]."))


def _validate_behavior(data: Any, prefix: str, findings: list[Finding]) -> None:
    if not isinstance(data, dict):
        findings.append(
            _defect(len(findings) + 1, "D32", prefix, "BehaviorEvidence object", type(data).__name__, "Provide a BehaviorEvidence dict.")
        )
        return
    if not isinstance(data.get("schemaVersion"), str) or not _SEMVER_RE.match(data["schemaVersion"]):
        findings.append(_defect(len(findings) + 1, "D32", f"{prefix}.schemaVersion", "SemVer string", repr(data.get("schemaVersion")), "Provide a SemVer schemaVersion."))
    for key in ("skill", "anchorScenarioId"):
        if not isinstance(data.get(key), str) or not data.get(key):
            findings.append(_defect(len(findings) + 1, "D32", f"{prefix}.{key}", "non-empty str", repr(data.get(key)), f"Provide {key}."))
    for runs_key in ("baselineRuns", "guidedRuns"):
        runs = data.get(runs_key)
        if not isinstance(runs, list):
            findings.append(_defect(len(findings) + 1, "D32", f"{prefix}.{runs_key}", "list[BehaviorRun]", type(runs).__name__, f"Provide {runs_key} list."))
            continue
        for i, run in enumerate(runs):
            rloc = f"{prefix}.{runs_key}[{i}]"
            if not isinstance(run, dict):
                findings.append(_defect(len(findings) + 1, "D32", rloc, "BehaviorRun object", type(run).__name__, "Provide a BehaviorRun dict."))
                continue
            for sk in ("runId", "timestamp"):
                if not isinstance(run.get(sk), str) or not run.get(sk):
                    findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.{sk}", "non-empty str", repr(run.get(sk)), f"Provide {sk}."))
            for hk in ("sourceSha256", "responseSha256"):
                if not isinstance(run.get(hk), str) or not _SHA256_RE.match(run[hk]):
                    findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.{hk}", "64-char hex sha256", repr(run.get(hk)), f"Provide valid {hk}."))
            if not isinstance(run.get("passed"), bool):
                findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.passed", "bool", repr(run.get("passed")), "Set passed to a boolean."))
            adj = run.get("adjudication")
            if not isinstance(adj, dict):
                findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.adjudication", "BehaviorAdjudication object", type(adj).__name__, "Provide adjudication object."))
            else:
                if not isinstance(adj.get("reviewer"), str) or not adj.get("reviewer"):
                    findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.adjudication.reviewer", "non-empty str", repr(adj.get("reviewer")), "Provide adjudication reviewer."))
                if adj.get("decision") not in ("pass", "fail"):
                    findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.adjudication.decision", "pass | fail", repr(adj.get("decision")), "Set decision to pass or fail."))
                if not isinstance(adj.get("notes"), str) or not adj.get("notes"):
                    findings.append(_defect(len(findings) + 1, "D32", f"{rloc}.adjudication.notes", "non-empty str", repr(adj.get("notes")), "Provide adjudication notes."))


def validate_record(kind: str, data: dict[str, Any]) -> list[Finding]:
    """Validate a contract record and return defect Findings for any violations."""
    findings: list[Finding] = []
    validators = {
        "finding": _validate_finding,
        "check": _validate_check,
        "operation": _validate_operation,
        "artifact": _validate_artifact,
        "registry": _validate_registry,
        "prototype": _validate_prototype,
        "behavior": _validate_behavior,
    }
    validator = validators.get(kind)
    if validator is None:
        return [
            _defect(
                1,
                "D32",
                "$",
                f"one of {sorted(validators.keys())}",
                repr(kind),
                "Pass a supported contract record kind to validate_record().",
            )
        ]
    validator(data, "$", findings)
    return findings
