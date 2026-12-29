#!/usr/bin/env python3
"""Standalone stdlib validator for the materialized Morpho plugin package."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
from typing import Any

EXPECTED_NAME = "morpho"
EXPECTED_DISPLAY_NAME = "Morpho"
EXPECTED_VERSION = "0.2.0"
EXPECTED_SHORT_DESCRIPTION = "Design systems and UI/UX"
EXPECTED_CATEGORY = "design"
KERNEL_SKILL = "using-morpho"
KERNEL_SHARED_SUBDIRS = {"references", "assets", "templates", "scripts"}
PORTABLE_PLUGIN_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/plugin.schema.json"
PORTABLE_MCP_SCHEMA = "https://agent-plugins.org/schemas/1.0.0/mcp.schema.json"

EXPECTED_SKILLS = sorted([
    "auditing-interfaces",
    "building-design-systems",
    "crafting-interfaces",
    "designing-experiences",
    "designing-interactions",
    "engineering-motion",
    "prototyping-flows",
    "stress-testing-interfaces",
    "using-morpho",
    "writing-ux-copy",
])

PROVIDER_MANIFESTS = [
    "plugin.json",
    ".antigravity-plugin/plugin.json",
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".kimi-plugin/plugin.json",
]

FORBIDDEN_PORTABLE_ROOT_KEYS = {
    "interface",
    "publisher",
    "hooks",
    "prompts",
    "suggestedPrompts",
    "category",
    "developerName",
    "shortDescription",
    "homepage",
}

FORBIDDEN_TOP_DIRS = {
    "analysis",
    "specs",
    "plans",
    "validation",
    "transcripts",
    "tests",
    "node_modules",
    "__pycache__",
    ".pytest_cache",
    ".venv",
    "venv",
    ".git",
}

REQUIRED_PACKAGE_FILES = [
    "LICENSE",
    "README.md",
    "GUIDE.md",
    "MIGRATION.md",
    "SOURCES.md",
    "CHANGELOG.md",
    "THIRD-PARTY-NOTICES.md",
    "assets/logo.svg",
    "assets/banner.svg",
    ".antigravity-plugin/README.md",
    "resource-manifest.json",
    "scripts/validate-package.py",
]

MACHINE_PATH_RE = re.compile(
    r"(?:(?<![A-Za-z])[A-Za-z]:[\\/]|/(?:Users|home)/[^\s\"')]+)"
)
SECRET_RE = re.compile(
    r"(?:-----BEGIN [A-Z ]*PRIVATE KEY-----|sk-[A-Za-z0-9]{20,}|ghp_[A-Za-z0-9]{20,}|AIza[0-9A-Za-z_-]{30,})"
)
FRONTMATTER_RE = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.DOTALL)


def _sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def _parse_frontmatter_fields(block: str) -> dict[str, str] | None:
    fields: dict[str, str] = {}
    for raw_line in block.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        m = re.match(r"^([a-zA-Z0-9_-]+):\s*(.+)$", line)
        if not m:
            return None
        val = m.group(2).strip()
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        fields[m.group(1)] = val
    return fields


def _scan_text_file(root: Path, path: Path, errors: list[str]) -> None:
    rel = path.relative_to(root).as_posix()
    try:
        content = path.read_text(encoding="utf-8")
    except UnicodeDecodeError:
        return
    if MACHINE_PATH_RE.search(content):
        errors.append(f"Machine path leaked in {rel}")
    if SECRET_RE.search(content):
        errors.append(f"Potential secret detected in {rel}")


def _is_allowed_link_target(target: Path, sroot: Path, kernel_root: Path) -> bool:
    if target.is_relative_to(sroot):
        return True
    if target.is_relative_to(kernel_root):
        rel = target.relative_to(kernel_root)
        if len(rel.parts) >= 2 and rel.parts[0] in KERNEL_SHARED_SUBDIRS:
            return True
    return False


def validate_package(root: Path) -> dict[str, Any]:
    errors: list[str] = []
    root = Path(root).resolve()

    if not root.is_dir():
        return {
            "valid": False,
            "package": str(root),
            "version": EXPECTED_VERSION,
            "skillsChecked": 0,
            "errors": [f"Package root directory does not exist: {root}"],
        }

    for item in root.rglob("*"):
        rel = item.relative_to(root).as_posix()
        if item.is_symlink():
            errors.append(f"Symlink forbidden: {rel}")
            continue
        if item.is_dir() and item.name in FORBIDDEN_TOP_DIRS:
            errors.append(f"Forbidden directory present: {rel}")
            continue
        if item.is_file() and item.suffix.lower() in {".md", ".json", ".py", ".txt", ".svg", ".html", ".css", ".js"}:
            _scan_text_file(root, item, errors)

    # 1. Validate portable root and provider overlay manifests
    for rel in PROVIDER_MANIFESTS:
        p = root / rel
        if not p.is_file():
            errors.append(f"Missing manifest: {rel}")
            continue
        try:
            data = json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {rel}: {exc}")
            continue
        if not isinstance(data, dict):
            errors.append(f"{rel}: manifest must be a JSON object")
            continue
        if data.get("name") != EXPECTED_NAME:
            errors.append(f"{rel}: name {data.get('name')!r} != {EXPECTED_NAME!r}")
        if data.get("version") != EXPECTED_VERSION:
            errors.append(f"{rel}: version {data.get('version')!r} != {EXPECTED_VERSION!r}")

        if rel == "plugin.json":
            if data.get("$schema") != PORTABLE_PLUGIN_SCHEMA:
                errors.append(f"plugin.json: $schema {data.get('$schema')!r} != {PORTABLE_PLUGIN_SCHEMA!r}")
            if data.get("displayName") != EXPECTED_DISPLAY_NAME:
                errors.append(f"plugin.json: displayName {data.get('displayName')!r} != {EXPECTED_DISPLAY_NAME!r}")
            bad_keys = sorted(FORBIDDEN_PORTABLE_ROOT_KEYS.intersection(data.keys()))
            if bad_keys:
                errors.append(f"plugin.json: forbidden portable root field(s): {bad_keys}")
        elif rel == ".antigravity-plugin/plugin.json":
            if data.get("displayName") != EXPECTED_DISPLAY_NAME:
                errors.append(f"{rel}: displayName {data.get('displayName')!r} != {EXPECTED_DISPLAY_NAME!r}")
        elif rel == ".cursor-plugin/plugin.json":
            if data.get("displayName") != EXPECTED_DISPLAY_NAME:
                errors.append(f"{rel}: displayName {data.get('displayName')!r} != {EXPECTED_DISPLAY_NAME!r}")
            if data.get("category") != EXPECTED_CATEGORY:
                errors.append(f"{rel}: category {data.get('category')!r} != {EXPECTED_CATEGORY!r}")
        elif rel == ".codex-plugin/plugin.json":
            iface = data.get("interface")
            if not isinstance(iface, dict):
                errors.append(f"{rel}: missing interface object")
            else:
                if iface.get("displayName") != EXPECTED_DISPLAY_NAME:
                    errors.append(f"{rel}: interface.displayName != {EXPECTED_DISPLAY_NAME!r}")
                if iface.get("shortDescription") != EXPECTED_SHORT_DESCRIPTION:
                    errors.append(f"{rel}: interface.shortDescription != {EXPECTED_SHORT_DESCRIPTION!r}")
                if iface.get("category") != EXPECTED_CATEGORY:
                    errors.append(f"{rel}: interface.category != {EXPECTED_CATEGORY!r}")
        elif rel == ".kimi-plugin/plugin.json":
            iface = data.get("interface")
            if not isinstance(iface, dict):
                errors.append(f"{rel}: missing interface object")
            else:
                if iface.get("displayName") != EXPECTED_DISPLAY_NAME:
                    errors.append(f"{rel}: interface.displayName != {EXPECTED_DISPLAY_NAME!r}")
                if iface.get("shortDescription") != EXPECTED_SHORT_DESCRIPTION:
                    errors.append(f"{rel}: interface.shortDescription != {EXPECTED_SHORT_DESCRIPTION!r}")

    # 2. Validate MCP configs
    for mcp_rel in ("mcp.json", ".mcp.json", "mcp_config.json"):
        p = root / mcp_rel
        if not p.is_file():
            errors.append(f"Missing MCP config: {mcp_rel}")
            continue
        try:
            cfg = json.loads(p.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in {mcp_rel}: {exc}")
            continue
        if not isinstance(cfg, dict) or not isinstance(cfg.get("mcpServers"), dict):
            errors.append(f"{mcp_rel}: invalid MCP shape (mcpServers must be an object)")
        if mcp_rel == "mcp.json" and cfg.get("$schema") != PORTABLE_MCP_SCHEMA:
            errors.append(f"mcp.json: $schema {cfg.get('$schema')!r} != {PORTABLE_MCP_SCHEMA!r}")

    # 3. Validate required docs, notices, license, assets, and self-validator
    for req in REQUIRED_PACKAGE_FILES:
        if not (root / req).is_file():
            errors.append(f"Missing required package file: {req}")

    # 4. Validate skills inventory
    skills_dir = root / "skills"
    if not skills_dir.is_dir():
        errors.append("Missing skills/ directory")
        return {
            "valid": False,
            "package": str(root),
            "version": EXPECTED_VERSION,
            "skillsChecked": 0,
            "errors": errors,
        }

    found_skills = sorted(p.name for p in skills_dir.iterdir() if p.is_dir())
    if found_skills != EXPECTED_SKILLS:
        errors.append(f"Skill set mismatch: found {found_skills}, expected {EXPECTED_SKILLS}")

    kernel_root = (skills_dir / KERNEL_SKILL).resolve()

    for skill_name in found_skills:
        sroot = (skills_dir / skill_name).resolve()
        skill_md = sroot / "SKILL.md"
        if not skill_md.is_file():
            errors.append(f"{skill_name}: missing SKILL.md")
            continue
        text = skill_md.read_text(encoding="utf-8")
        fm_match = FRONTMATTER_RE.match(text)
        if not fm_match:
            errors.append(f"{skill_name}: invalid YAML frontmatter block")
        else:
            fields = _parse_frontmatter_fields(fm_match.group(1))
            if not fields or fields.get("name") != skill_name or not str(fields.get("description", "")).startswith("Use when"):
                errors.append(f"{skill_name}: invalid frontmatter fields or name/description mismatch")
            if len(fm_match.group(0)) > 1024:
                errors.append(f"{skill_name}: frontmatter exceeds 1024 characters")

        for md_file in sroot.rglob("*.md"):
            content = md_file.read_text(encoding="utf-8")
            stripped = re.sub(r"```.*?```", "", content, flags=re.DOTALL)
            stripped = re.sub(r"`[^`]+`", "", stripped)
            for link in re.findall(r"\]\(([^\s)]+)\)", stripped):
                if re.match(r"^[a-zA-Z]+:", link) or link.startswith("#"):
                    continue
                target = (md_file.parent / link.split("#")[0]).resolve()
                if not _is_allowed_link_target(target, sroot, kernel_root):
                    errors.append(f"{skill_name}: non-local link '{link}' in {md_file.relative_to(sroot).as_posix()}")
                elif not target.exists():
                    errors.append(f"{skill_name}: missing local link '{link}' in {md_file.relative_to(sroot).as_posix()}")

        for jf in sroot.rglob("*.json"):
            try:
                json.loads(jf.read_text(encoding="utf-8"))
            except Exception as exc:
                errors.append(f"{skill_name}: invalid JSON in {jf.relative_to(sroot).as_posix()}: {exc}")

    # 5. Validate resource-manifest.json completeness and hash integrity
    manifest_path = root / "resource-manifest.json"
    if manifest_path.is_file():
        try:
            rm = json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"Invalid JSON in resource-manifest.json: {exc}")
            rm = None
        if isinstance(rm, dict):
            if rm.get("version") != EXPECTED_VERSION or rm.get("name") != EXPECTED_NAME:
                errors.append("resource-manifest.json: name/version mismatch")
            skill_entries = rm.get("skills", {})
            for skill_name in EXPECTED_SKILLS:
                if skill_name not in skill_entries:
                    errors.append(f"resource-manifest.json: missing entry for skill {skill_name}")
                    continue
                sroot = skills_dir / skill_name
                if not sroot.is_dir():
                    continue
                declared = skill_entries[skill_name]
                for rel_file, expected_hash in declared.get("files", {}).items():
                    fpath = sroot / rel_file
                    if not fpath.is_file():
                        errors.append(f"{skill_name}: missing declared resource {rel_file}")
                    else:
                        actual = _sha256_file(fpath)
                        if actual != expected_hash:
                            errors.append(f"{skill_name}: hash mismatch on {rel_file} (expected {expected_hash[:12]}, got {actual[:12]})")

    return {
        "valid": len(errors) == 0,
        "package": str(root),
        "version": EXPECTED_VERSION,
        "skillsChecked": len(found_skills),
        "errors": errors,
    }


def run_self_tests(root: Path) -> dict[str, Any]:
    cases: list[dict[str, Any]] = []

    def test_case(name: str, mutator, expect_substring: str) -> None:
        with tempfile.TemporaryDirectory() as td:
            copy_root = Path(td) / EXPECTED_NAME
            shutil.copytree(root, copy_root)
            mutator(copy_root)
            res = validate_package(copy_root)
            caught = (not res["valid"]) and any(expect_substring.lower() in err.lower() for err in res["errors"])
            cases.append({"case": name, "caught": caught, "expected": expect_substring, "errors": res["errors"][:3]})

    test_case(
        "extra_legacy_skill",
        lambda r: (r / "skills/design-system-create").mkdir() or (r / "skills/design-system-create/SKILL.md").write_text("---\nname: design-system-create\ndescription: Use when legacy.\n---\n", encoding="utf-8"),
        "skill set mismatch",
    )
    test_case(
        "non_local_sibling_link",
        lambda r: (r / "skills/building-design-systems/SKILL.md").write_text(
            (r / "skills/building-design-systems/SKILL.md").read_text(encoding="utf-8") + "\n[bad](../designing-experiences/SKILL.md)\n",
            encoding="utf-8",
        ),
        "non-local link",
    )
    test_case(
        "stale_resource_hash",
        lambda r: (r / "skills/using-morpho/references/motion-behavior.md").write_text("# drifted\n", encoding="utf-8"),
        "hash mismatch",
    )
    test_case(
        "manifest_version_drift",
        lambda r: (r / ".claude-plugin/plugin.json").write_text(
            (r / ".claude-plugin/plugin.json").read_text(encoding="utf-8").replace(EXPECTED_VERSION, "9.9.9"),
            encoding="utf-8",
        ),
        "version",
    )
    test_case(
        "leaked_machine_path",
        lambda r: (r / "GUIDE.md").write_text(
            (r / "GUIDE.md").read_text(encoding="utf-8") + "\nSee " + "C:" + chr(92) + "Users" + chr(92) + "leak" + chr(92) + "file.md\n",
            encoding="utf-8",
        ),
        "machine path",
    )
    test_case(
        "forbidden_portable_root_field",
        lambda r: (r / "plugin.json").write_text(
            json.dumps({**json.loads((r / "plugin.json").read_text(encoding="utf-8")), "interface": {}}),
            encoding="utf-8",
        ),
        "forbidden",
    )

    return {"selfTestPassed": all(c["caught"] for c in cases), "cases": cases}


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Morpho plugin package.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    res = validate_package(args.root)
    if args.self_test:
        st = run_self_tests(args.root)
        res["selfTest"] = st
        print(json.dumps(res, indent=2))
        return 0 if (res["valid"] and st["selfTestPassed"]) else 1
    print(json.dumps(res, indent=2))
    return 0 if res["valid"] else 1


if __name__ == "__main__":
    sys.exit(main())
