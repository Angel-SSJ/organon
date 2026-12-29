"""Artifact registry, transitive dependency propagation, and discovery coverage."""

from __future__ import annotations

import copy
import hashlib
import json
from pathlib import Path
from typing import Any

from .contracts import (
    VALID_SYSTEM_STATES,
    ArtifactRecord,
    is_safe_relative_path,
    project_path,
    validate_record,
)

REGISTRY_REL_PATH = "docs/morpho/registry.json"

_ASSETS_DIR = Path(__file__).resolve().parents[2] / "assets"
_LAYERS_ASSET_PATH = _ASSETS_DIR / "layers.json"

_DEFAULT_LAYER_DEFS: tuple[tuple[str, str | None, list[str]], ...] = (
    ("identity-and-philosophy", None, []),
    ("color-palette", "color", ["identity-and-philosophy"]),
    ("typography", "typography", ["identity-and-philosophy"]),
    ("spacing-layout-zindex", "spacing", ["identity-and-philosophy"]),
    ("shape-radius-stroke", "shape", ["identity-and-philosophy"]),
    ("elevation-and-shadows", "elevation", ["identity-and-philosophy", "color-palette"]),
    ("motion-and-animation", "motion", ["identity-and-philosophy"]),
    ("opacity-and-interaction-state", "opacity", ["identity-and-philosophy", "color-palette"]),
    ("sizing", "sizing", ["identity-and-philosophy", "spacing-layout-zindex"]),
)


def _load_layer_definitions() -> tuple[list[dict[str, Any]], dict[str, set[str]]]:
    """Load canonical layer definitions and category-to-slug aliases from layers.json."""
    layers_list: list[dict[str, Any]] = []
    aliases: dict[str, set[str]] = {}
    if _LAYERS_ASSET_PATH.is_file():
        doc = json.loads(_LAYERS_ASSET_PATH.read_text(encoding="utf-8"))
        for item in doc.get("layers", []):
            slug = item["slug"]
            category = item.get("category")
            deps = list(item.get("dependsOn", []))
            layers_list.append({"slug": slug, "category": category, "dependsOn": deps})
            if isinstance(category, str) and category:
                aliases.setdefault(category, set()).add(slug)
                aliases.setdefault(slug, set()).add(category)
    else:
        for slug, category, deps in _DEFAULT_LAYER_DEFS:
            layers_list.append({"slug": slug, "category": category, "dependsOn": list(deps)})
            if category:
                aliases.setdefault(category, set()).add(slug)
                aliases.setdefault(slug, set()).add(category)
    return layers_list, aliases


def sha256_bytes(data: bytes) -> str:
    """Return lowercase 64-character SHA-256 hex digest of `data`."""
    return hashlib.sha256(data).hexdigest()


def sha256_file(path: Path) -> str:
    """Return lowercase 64-character SHA-256 hex digest of the file at `path`."""
    file_path = Path(path)
    if not file_path.is_file():
        raise FileNotFoundError(f"File not found: {file_path}")
    digest = hashlib.sha256()
    with file_path.open("rb") as handle:
        for chunk in iter(lambda: handle.read(65536), b""):
            digest.update(chunk)
    return digest.hexdigest()


def default_registry(system_state: str = "partial") -> dict[str, Any]:
    """Return a contract-valid empty registry initialized with canonical layer states."""
    if system_state not in VALID_SYSTEM_STATES:
        raise ValueError(
            f"Invalid system_state {system_state!r}; expected one of {sorted(VALID_SYSTEM_STATES)}"
        )
    layer_defs, _ = _load_layer_definitions()
    layers = {
        item["slug"]: {
            "status": "missing",
            "dependsOn": list(item["dependsOn"]),
            "revision": 0,
        }
        for item in layer_defs
    }
    return {
        "schemaVersion": "1.0.0",
        "ruleRevision": "1.0.0",
        "systemRevision": 0,
        "systemState": system_state,
        "layers": layers,
        "artifacts": {},
        "consumers": {},
    }


def load_registry(workdir: Path) -> dict[str, Any]:
    """Load and validate `docs/morpho/registry.json` strictly within `workdir`."""
    reg_path = project_path(workdir, REGISTRY_REL_PATH)
    if not reg_path.is_file():
        raise FileNotFoundError(f"Registry file not found: {reg_path}")
    try:
        raw_text = reg_path.read_text(encoding="utf-8")
        data = json.loads(raw_text)
    except (UnicodeDecodeError, json.JSONDecodeError) as exc:
        raise ValueError(f"Invalid registry JSON at {REGISTRY_REL_PATH}: {exc}") from exc

    if not isinstance(data, dict):
        raise ValueError("Registry JSON root must be an object.")

    findings = validate_record("registry", data)
    if findings:
        details = "; ".join(f"{f['evidence'][0]['location']}: {f['observed']}" for f in findings)
        raise ValueError(f"Registry failed contract validation: {details}")

    # Enforce containment on every recorded artifact and consumer path
    for section in ("artifacts", "consumers"):
        for rec in data.get(section, {}).values():
            project_path(workdir, rec["path"])

    return data


def register_artifact(
    registry: dict[str, Any],
    artifact: ArtifactRecord,
    is_consumer: bool = False,
) -> dict[str, Any]:
    """Return an updated copy of `registry` with validated `artifact` registered."""
    findings = validate_record("artifact", dict(artifact))
    if findings:
        details = "; ".join(f"{f['evidence'][0]['location']}: {f['observed']}" for f in findings)
        raise ValueError(f"Invalid ArtifactRecord: {details}")

    if not is_safe_relative_path(artifact["path"]):
        raise ValueError(f"Artifact path escapes project root: {artifact['path']!r}")

    updated = copy.deepcopy(registry)
    target_key = "consumers" if is_consumer else "artifacts"
    target_map = updated.setdefault(target_key, {})
    target_map[artifact["id"]] = copy.deepcopy(dict(artifact))
    return updated


def _expand_layer_triggers(
    registry: dict[str, Any],
    changed_ids: set[str],
) -> tuple[set[str], set[str]]:
    """Expand changed IDs into (exact_dependency_triggers, layer_slug_triggers)."""
    _, aliases = _load_layer_definitions()
    registry_layers = registry.get("layers", {})

    dep_triggers: set[str] = set()
    layer_slugs: set[str] = set()

    for raw_id in changed_ids:
        if not isinstance(raw_id, str) or not raw_id:
            continue
        dep_triggers.add(raw_id)
        if raw_id.startswith("layer:"):
            slug = raw_id[len("layer:") :]
            if slug:
                layer_slugs.add(slug)
                dep_triggers.add(slug)
        elif ":" not in raw_id:
            layer_slugs.add(raw_id)
            dep_triggers.add(f"layer:{raw_id}")

    # Expand category <-> canonical layer slug aliases (e.g., color <-> color-palette)
    expanded_slugs = set(layer_slugs)
    for slug in list(layer_slugs):
        for alias in aliases.get(slug, set()):
            expanded_slugs.add(alias)
            dep_triggers.add(alias)
            dep_triggers.add(f"layer:{alias}")

    # Propagate through registry layer dependency graph (dependsOn)
    changed = True
    while changed:
        changed = False
        for lyr_slug, lyr_state in registry_layers.items():
            if lyr_slug in expanded_slugs:
                continue
            deps = lyr_state.get("dependsOn", []) if isinstance(lyr_state, dict) else []
            if any(dep in expanded_slugs for dep in deps):
                expanded_slugs.add(lyr_slug)
                dep_triggers.add(lyr_slug)
                dep_triggers.add(f"layer:{lyr_slug}")
                for alias in aliases.get(lyr_slug, set()):
                    expanded_slugs.add(alias)
                    dep_triggers.add(alias)
                    dep_triggers.add(f"layer:{alias}")
                changed = True

    return dep_triggers, expanded_slugs


def affected_consumers(
    registry: dict[str, Any],
    changed_ids: set[str],
) -> list[ArtifactRecord]:
    """Compute full transitive dependency closure across both artifacts and consumers."""
    if not changed_ids:
        return []

    dep_triggers, layer_slugs = _expand_layer_triggers(registry, set(changed_ids))

    candidates: dict[str, dict[str, Any]] = {}
    for section in ("artifacts", "consumers"):
        mapping = registry.get(section, {})
        if isinstance(mapping, dict):
            for rec_id, rec in mapping.items():
                candidates[rec_id] = rec

    affected_ids: set[str] = set()
    active_triggers = set(dep_triggers)

    changed = True
    while changed:
        changed = False
        for rec_id, rec in candidates.items():
            if rec_id in affected_ids or rec_id in changed_ids:
                continue
            rec_deps = rec.get("dependencies", [])
            rec_layers = rec.get("layers", [])

            dep_match = False
            for dep in rec_deps:
                if dep in active_triggers:
                    dep_match = True
                    break
                if isinstance(dep, str) and dep.startswith("layer:"):
                    if dep[len("layer:") :] in layer_slugs:
                        dep_match = True
                        break

            layer_match = any(lyr in layer_slugs for lyr in rec_layers)

            if dep_match or layer_match:
                affected_ids.add(rec_id)
                active_triggers.add(rec_id)
                changed = True

    return [copy.deepcopy(candidates[rid]) for rid in sorted(affected_ids)]


def mark_consumers_stale(
    registry: dict[str, Any],
    changed_ids: set[str],
) -> tuple[dict[str, Any], list[str]]:
    """Mark all transitively affected artifacts and consumers with `verification = 'stale'`."""
    affected = affected_consumers(registry, changed_ids)
    affected_ids = [rec["id"] for rec in affected]

    updated = copy.deepcopy(registry)
    for rid in affected_ids:
        if rid in updated.get("artifacts", {}):
            updated["artifacts"][rid]["verification"] = "stale"
        if rid in updated.get("consumers", {}):
            updated["consumers"][rid]["verification"] = "stale"

    return updated, affected_ids


def _norm_rel(path_str: str) -> str:
    return path_str.replace("\\", "/")


def discovery_coverage(
    registry: dict[str, Any],
    observed_paths: list[str] | None = None,
) -> dict[str, Any]:
    """Report registered vs. unregistered/unknown consumer paths honestly."""
    registered_consumers = sorted(
        {
            _norm_rel(rec["path"])
            for rec in registry.get("consumers", {}).values()
            if isinstance(rec, dict) and isinstance(rec.get("path"), str)
        }
    )
    registered_artifacts = sorted(
        {
            _norm_rel(rec["path"])
            for rec in registry.get("artifacts", {}).values()
            if isinstance(rec, dict) and isinstance(rec.get("path"), str)
        }
    )
    known_paths = set(registered_consumers) | set(registered_artifacts)

    if observed_paths is None:
        observed: list[str] = []
        unregistered: list[str] = []
        missing_from_observed: list[str] = []
        coverage_status = "unobserved"
        note = (
            "No observed workspace paths were supplied; coverage reflects registered records only "
            "and is not exhaustive."
        )
    else:
        observed = sorted({_norm_rel(p) for p in observed_paths if isinstance(p, str) and p})
        unregistered = sorted(p for p in observed if p not in known_paths)
        observed_set = set(observed)
        missing_from_observed = sorted(p for p in registered_consumers if p not in observed_set)
        if unregistered:
            coverage_status = "partial"
            note = (
                f"{len(unregistered)} observed path(s) are unregistered in the design registry; "
                "verification cannot be claimed as exhaustive."
            )
        else:
            coverage_status = "observed-registered-only"
            note = (
                "All supplied observed paths are registered, but unseen workspace files may still "
                "exist; coverage is not exhaustive."
            )

    return {
        "registeredConsumers": registered_consumers,
        "registeredArtifacts": registered_artifacts,
        "observedPaths": observed,
        "unregisteredPaths": unregistered,
        "missingFromObserved": missing_from_observed,
        "exhaustive": False,
        "coverageStatus": coverage_status,
        "note": note,
    }
