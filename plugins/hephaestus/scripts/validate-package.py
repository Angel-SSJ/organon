#!/usr/bin/env python3
"""Static validator for the hephaestus plugin package (Python 3 stdlib only).

Usage:
    python scripts/validate-package.py [--root <package dir>] [--json]
    python scripts/validate-package.py --self-test

Exit codes: 0 pass, 1 violations, 2 usage error.
"""

from __future__ import annotations

import argparse
import json
import re
import shutil
import sys
import tempfile
from collections import Counter
from pathlib import Path

NAME = "hephaestus"
VERSION = "0.1.0"
DESCRIPTION = (
    "Stack-agnostic sixteen-skill SDLC suite: discovery, living codebase context, architecture design, "
    "worktree safety, parallel-ready planning, rigorous test matrices, disciplined execution, TDD, "
    "systematic debugging, code review, evidence-based verification, safe pull requests, audits, and skill authoring."
)

ROSTER = {
    "using-hephaestus": "KRN",
    "discovering-requirements": "DSC",
    "surveying-codebase": "SRV",
    "designing-architecture": "ARC",
    "managing-worktrees": "WTR",
    "planning-work": "PLN",
    "designing-test-matrices": "MTX",
    "executing-plans": "EXE",
    "coding-with-restraint": "RST",
    "driving-tests-first": "TST",
    "debugging-systematically": "DBG",
    "reviewing-code": "REV",
    "verifying-before-completion": "VER",
    "delivering-pull-requests": "DLV",
    "auditing-codebase": "AUD",
    "writing-skills": "SKL",
}
MANIFESTS = [
    "plugin.json",
    ".claude-plugin/plugin.json",
    ".codex-plugin/plugin.json",
    ".cursor-plugin/plugin.json",
    ".kimi-plugin/plugin.json",
    ".antigravity-plugin/plugin.json",
]
MCP_FILES = ["mcp.json", ".mcp.json", "mcp_config.json"]
SECTIONS = ["Overview", "Gates", "Recipe", "Output contract", "Pressure traps", "Red flags", "Handoff"]
WORD_LIMITS = {"using-hephaestus": 400}
DEFAULT_WORD_LIMIT = 500
FORBIDDEN = ["super" + "powers", "pony" + "tail", "kar" + "pathy", "refactoring." + "guru", "ob" + "ra/"]
# Built from parts so this file does not match its own scan.
MACHINE_PATH_RE = re.compile(r"(?<![A-Za-z])[A-Za-z]:[\\/]|/Us" + "ers/|/ho" + "me/")
TEXT_EXT = {".md", ".json", ".py", ".svg", ".txt", ".yml", ".yaml", ".toml"}
SKIP_DIRS = {"__pycache__", ".git", "node_modules"}
SELF_REL = "scripts/validate-package.py"

CHECKER_REL = "skills/using-hephaestus/scripts/hephaestus_check.py"
CATALOG_CANON_DIR = "skills/designing-architecture/references/pattern-catalog"
REGISTRY_REL = "skills/using-hephaestus/references/artifact-contract.md"
CONTEXT_DIR = "skills/surveying-codebase/assets"
CONTEXT_HEADINGS = {
    "ARCHITECTURE": ["System purpose", "Layers and modules", "Dependency direction and boundaries", "Main flows", "Entry points", "Deployment topology"],
    "DESIGN-PATTERNS": ["Patterns in use", "Sanctioned patterns for new code", "Anti-patterns detected"],
    "GUARDRAILS": ["Rules", "Security rules", "Protected areas", "Forbidden dependencies and practices"],
    "CONVENTIONS": ["Naming", "Folder layout", "Error handling", "Logging", "Code style", "Commits branches and pull requests"],
    "TECH-STACK": ["Languages", "Frameworks", "Key dependencies", "Tooling", "Commands", "Environments"],
    "DATA-MODEL": ["Entities and relationships", "Storage", "Schemas and migrations", "Data ownership", "Invariants"],
    "INTEGRATIONS": ["External services", "APIs exposed", "APIs consumed", "Events and messages", "Contracts", "Extension points"],
    "TESTING": ["Test layers", "Frameworks", "How to run", "Fixtures and test data", "Coverage gates", "Known flaky tests"],
    "OPERATIONS": ["CI/CD", "Environments", "Release and deploy", "Observability", "Configuration and feature flags", "Runbooks"],
    "GLOSSARY": ["Terms"],
    "CURRENT-STATUS": ["Done", "In progress", "Known issues", "Technical debt", "Open audit findings", "Contradictions", "Substituted files", "Last refresh"],
}
BEGIN_RE = re.compile(r"^<!-- hephaestus:begin surveyed=\S+ date=\S+ mode=\S+ -->$")
END_MARK = "<!-- hephaestus:end -->"


# ---------------------------------------------------------------- helpers

def v(code: str, path: str, message: str) -> dict:
    return {"code": code, "path": path, "message": message}


def rel(root: Path, p: Path) -> str:
    return p.relative_to(root).as_posix()


def read(p: Path) -> str:
    return p.read_text(encoding="utf-8", errors="replace")


def split_frontmatter(text: str):
    """Return (front-matter inner text or None, body)."""
    m = re.match(r"\A---\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n|\Z)", text, re.S)
    if not m:
        return None, text
    return m.group(1), text[m.end():]


def fm_keys(fm: str) -> list[str]:
    return re.findall(r"^([A-Za-z_][\w-]*):", fm, re.M)


def fm_value(fm: str, key: str):
    m = re.search(rf"^{re.escape(key)}:[ \t]*(.*)$", fm, re.M)
    return m.group(1).strip() if m else None


def h2_headings(text: str) -> list[tuple[str, int]]:
    """(title, line index) of every `## ` heading outside fenced code."""
    out, fenced = [], False
    for i, line in enumerate(text.splitlines()):
        if line.lstrip().startswith("```"):
            fenced = not fenced
        elif not fenced:
            m = re.match(r"^## (.+?)\s*$", line)
            if m:
                out.append((m.group(1), i))
    return out


def section_lines(text: str, title: str) -> list[str]:
    lines = text.splitlines()
    hs = h2_headings(text)
    for n, (t, i) in enumerate(hs):
        if t == title:
            end = hs[n + 1][1] if n + 1 < len(hs) else len(lines)
            return lines[i + 1:end]
    return []


def skill_files(root: Path) -> list[Path]:
    return sorted(root.glob("skills/*/SKILL.md"))


def text_files(root: Path):
    for p in sorted(root.rglob("*")):
        if p.is_file() and p.suffix.lower() in TEXT_EXT and not (set(p.relative_to(root).parts) & SKIP_DIRS):
            yield p


# ---------------------------------------------------------------- checks (run in this order)

def check_manifest(root: Path) -> list[dict]:
    out = []
    for rp in MANIFESTS + MCP_FILES:
        p = root / rp
        if not p.is_file():
            out.append(v("V-MANIFEST", rp, "file is missing"))
            continue
        try:
            data = json.loads(read(p))
        except ValueError as exc:
            out.append(v("V-MANIFEST", rp, f"invalid JSON: {exc}"))
            continue
        if rp not in MANIFESTS:
            continue
        if not isinstance(data, dict):
            out.append(v("V-MANIFEST", rp, "manifest is not a JSON object"))
            continue
        if data.get("name") != NAME:
            out.append(v("V-MANIFEST", rp, f"name {data.get('name')!r} != {NAME!r}"))
        if data.get("version") != VERSION:
            out.append(v("V-MANIFEST", rp, f"version {data.get('version')!r} != {VERSION!r}"))
        if "description" in data and data["description"] != DESCRIPTION:
            out.append(v("V-MANIFEST", rp, "description differs from the shared description"))
    return out


def check_roster(root: Path) -> list[dict]:
    skills = root / "skills"
    if not skills.is_dir():
        return []
    return [v("V-ROSTER", f"skills/{d.name}", "directory is not in the skill roster")
            for d in sorted(skills.iterdir()) if d.is_dir() and d.name not in ROSTER]


def _parsed(root: Path):
    """Yield (skill dir name, relative path, front-matter or None, body) for each SKILL.md."""
    for p in skill_files(root):
        fm, body = split_frontmatter(read(p))
        yield p.parent.name, rel(root, p), fm, body


def check_frontmatter(root: Path) -> list[dict]:
    out = []
    for skill, rp, fm, _body in _parsed(root):
        if fm is None:
            out.append(v("V-FRONTMATTER", rp, "missing front-matter block"))
            continue
        name, desc = fm_value(fm, "name"), fm_value(fm, "description")
        if not name:
            out.append(v("V-FRONTMATTER", rp, "front-matter has no name"))
        elif name != skill:
            out.append(v("V-FRONTMATTER", rp, f"name {name!r} != folder {skill!r}"))
        if not desc:
            out.append(v("V-FRONTMATTER", rp, "front-matter has no description"))
        if len(fm) > 1024:
            out.append(v("V-FRONTMATTER", rp, f"front-matter is {len(fm)} characters (limit 1024)"))
    return out


def check_description(root: Path) -> list[dict]:
    out = []
    for _skill, rp, fm, _body in _parsed(root):
        desc = fm_value(fm, "description") if fm else None
        if desc and not desc.startswith("Use when"):
            out.append(v("V-DESCRIPTION", rp, "description must start with 'Use when'"))
    return out


def check_sections(root: Path) -> list[dict]:
    out = []
    for _skill, rp, _fm, body in _parsed(root):
        found = [t for t, _ in h2_headings(body) if t in SECTIONS]
        if found != SECTIONS:
            out.append(v("V-SECTIONS", rp, f"expected sections {SECTIONS} once each in order, found {found}"))
    return out


def check_words(root: Path) -> list[dict]:
    out = []
    for skill, rp, _fm, body in _parsed(root):
        limit = WORD_LIMITS.get(skill, DEFAULT_WORD_LIMIT)
        n = len(body.split())
        if n > limit:
            out.append(v("V-WORDS", rp, f"body has {n} words (limit {limit})"))
    return out


GATE_RE = re.compile(r"^- \*\*([A-Z]+)-(\d+)\*\*")


def _gates(root: Path):
    for skill, rp, _fm, body in _parsed(root):
        for line in section_lines(body, "Gates"):
            m = GATE_RE.match(line)
            if m:
                yield skill, rp, m.group(1), f"{m.group(1)}-{m.group(2)}"


def check_rule_prefix(root: Path) -> list[dict]:
    return [v("V-RULE-PREFIX", rp, f"rule {rid} must use prefix {ROSTER[skill]}")
            for skill, rp, prefix, rid in _gates(root) if skill in ROSTER and prefix != ROSTER[skill]]


def check_rule_dup(root: Path) -> list[dict]:
    seen: dict[str, str] = {}
    out = []
    for _skill, rp, _prefix, rid in _gates(root):
        if rid in seen:
            out.append(v("V-RULE-DUP", rp, f"rule {rid} is already defined in {seen[rid]}"))
        else:
            seen[rid] = rp
    return out


TOKEN_RE = re.compile(r"^[a-z]+(-[a-z]+)+$")
MARKER_RE = re.compile(r"REQUIRED (?:SUB-SKILL|BACKGROUND):\s*`([^`]+)`")


def check_xref(root: Path) -> list[dict]:
    out = []
    for _skill, rp, _fm, body in _parsed(root):
        tokens = re.findall(r"`([^`]+)`", "\n".join(section_lines(body, "Handoff"))) + MARKER_RE.findall(body)
        for tok in dict.fromkeys(tokens):
            if TOKEN_RE.match(tok) and tok not in ROSTER:
                out.append(v("V-XREF", rp, f"`{tok}` is not a roster skill"))
    return out


def check_copy_drift(root: Path) -> list[dict]:
    out = []
    pairs = []
    canon = root / CHECKER_REL
    for c in sorted(root.glob("skills/*/scripts/hephaestus_check.py")):
        pairs.append((canon, c))
    cat_dir = root / CATALOG_CANON_DIR
    for c in sorted(root.glob("skills/*/references/pattern-catalog/*.md")):
        pairs.append((cat_dir / c.name, c))
    for canon_f, copy in pairs:
        if copy == canon_f:
            continue
        if not canon_f.is_file():
            out.append(v("V-COPY-DRIFT", rel(root, copy), f"canonical file {rel(root, canon_f)} is missing"))
        elif copy.read_bytes() != canon_f.read_bytes():
            out.append(v("V-COPY-DRIFT", rel(root, copy), f"differs from canonical {rel(root, canon_f)}"))
    return out


def _registry(root: Path):
    """Parse the Template registry table: [(template, [keys], [headings])]."""
    rows = []
    for line in section_lines(read(root / REGISTRY_REL), "Template registry"):
        if not line.startswith("|"):
            continue
        cells = [c.strip().strip("`") for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] == "Template" or set(cells[0]) <= set("-: "):
            continue
        rows.append((cells[0], cells[1].split(", "), cells[2].split(", ")))
    return rows


def check_template(root: Path) -> list[dict]:
    if not (root / REGISTRY_REL).is_file():
        return []
    rows = _registry(root)
    if not rows:
        return [v("V-TEMPLATE", REGISTRY_REL, "no Template registry table found")]
    out = []
    for tmpl, keys, heads in rows:
        files = sorted(root.glob(f"skills/*/assets/{tmpl}"))
        if not files:
            out.append(v("V-TEMPLATE", REGISTRY_REL, f"registered template {tmpl} not found under skills/*/assets/"))
        for f in files:
            rp = rel(root, f)
            fm, body = split_frontmatter(read(f))
            if fm is None:
                out.append(v("V-TEMPLATE", rp, "missing front-matter block"))
            elif Counter(fm_keys(fm)) != Counter(keys):
                out.append(v("V-TEMPLATE", rp, f"front-matter keys {fm_keys(fm)} != registry {keys}"))
            lines = {ln.rstrip() for ln in body.splitlines()}
            out.extend(v("V-TEMPLATE", rp, f"missing heading '## {h}'") for h in heads if f"## {h}" not in lines)
    return out


def check_context_template(root: Path) -> list[dict]:
    if not (root / CONTEXT_DIR).is_dir():
        return []
    out = []
    for name, expected in CONTEXT_HEADINGS.items():
        rp = f"{CONTEXT_DIR}/{name}-template.md"
        p = root / rp
        if not p.is_file():
            out.append(v("V-CONTEXT-TEMPLATE", rp, "file is missing"))
            continue
        text = read(p)
        lines = text.splitlines()
        nonblank = [i for i, ln in enumerate(lines) if ln.strip()]
        first, last = (nonblank[0], nonblank[-1]) if nonblank else (0, 0)
        if not nonblank or not BEGIN_RE.match(lines[first].strip()):
            out.append(v("V-CONTEXT-TEMPLATE", rp, "must open with the hephaestus:begin marker"))
        if not nonblank or lines[last].strip() != END_MARK:
            out.append(v("V-CONTEXT-TEMPLATE", rp, "must close with the hephaestus:end marker"))
        heads = h2_headings(text)
        if Counter(t for t, _ in heads) != Counter(expected):
            out.append(v("V-CONTEXT-TEMPLATE", rp, f"## headings {[t for t, _ in heads]} != expected {expected}"))
        if nonblank and any(not (first < i < last) for _, i in heads):
            out.append(v("V-CONTEXT-TEMPLATE", rp, "## headings must sit between the markers"))
    return out


def check_machine_path(root: Path) -> list[dict]:
    out = []
    for p in text_files(root):
        m = MACHINE_PATH_RE.search(read(p))
        if m:
            out.append(v("V-MACHINE-PATH", rel(root, p), f"machine-specific path {m.group(0)!r}"))
    return out


def check_forbidden(root: Path) -> list[dict]:
    out = []
    for p in text_files(root):
        rp = rel(root, p)
        if rp == SELF_REL:
            continue
        low = read(p).lower()
        out.extend(v("V-FORBIDDEN", rp, f"contains forbidden string {w!r}") for w in FORBIDDEN if w in low)
    return out


CHECKS = [check_manifest, check_roster, check_frontmatter, check_description, check_sections, check_words,
          check_rule_prefix, check_rule_dup, check_xref, check_copy_drift, check_template,
          check_context_template, check_machine_path, check_forbidden]


def validate(root: Path) -> list[dict]:
    root = root.resolve()
    out: list[dict] = []
    for check in CHECKS:
        out.extend(check(root))
    return out


# ---------------------------------------------------------------- self-test

SKILL_TMPL = """---
name: {name}
description: {desc}
---

## Overview
Core idea.

## Gates
{gates}

## Recipe
1. Do the thing.

## Output contract
Nothing is written.

## Pressure traps
| Excuse | Response |
|---|---|
| later | now |

## Red flags
- none

## Handoff
{handoff}
"""


def skill_md(name="using-hephaestus", desc="Use when starting any engineering task.",
             gates="- **KRN-01** Example rule.", handoff="Next: `discovering-requirements`.") -> str:
    return SKILL_TMPL.format(name=name, desc=desc, gates=gates, handoff=handoff)


def context_template(name: str) -> str:
    heads = "\n\n".join(f"## {h}\nTBD" for h in CONTEXT_HEADINGS[name])
    return f"<!-- hephaestus:begin surveyed=<sha> date=<YYYY-MM-DD> mode=<init|refresh|scoped> -->\n\n{heads}\n\n{END_MARK}\n"


def build_good_package(d: Path) -> None:
    def w(rp: str, content: str) -> None:
        p = d / rp
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding="utf-8")

    for m in MANIFESTS:
        w(m, json.dumps({"name": NAME, "version": VERSION, "description": DESCRIPTION}))
    for f in MCP_FILES:
        w(f, json.dumps({"mcpServers": {}}))
    w("skills/using-hephaestus/SKILL.md", skill_md())
    w(REGISTRY_REL, "# Artifact contract\n\n## Template registry\n\n"
      "| Template | Front-matter keys | Required headings |\n|---|---|---|\n"
      "| discovery-template.md | id, type, status, created, links | Problem |\n")
    w("skills/discovering-requirements/assets/discovery-template.md",
      "---\nid: x\ntype: discovery\nstatus: draft\ncreated: 2026-01-01\nlinks:\n  design: none\n---\n\n## Problem\nTBD\n")
    w(CHECKER_REL, "# canonical\n")


def _edit(rp: str, fn):
    def apply(d: Path) -> None:
        p = d / rp
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(fn(p.read_text(encoding="utf-8") if p.exists() else ""), encoding="utf-8")
    return apply


def _set(rp: str, content: str):
    return _edit(rp, lambda _old: content)


def _sub(rp: str, old: str, new: str):
    return _edit(rp, lambda t: t.replace(old, new, 1))


def _ctx_only(d: Path) -> None:
    p = d / CONTEXT_DIR / "ARCHITECTURE-template.md"
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(context_template("ARCHITECTURE"), encoding="utf-8")


KSKILL = "skills/using-hephaestus/SKILL.md"
DSKILL = "skills/discovering-requirements/SKILL.md"
DTMPL = "skills/discovering-requirements/assets/discovery-template.md"
# The machine-path and forbidden fixtures are assembled from parts so this file never matches its own scans.
BAD_PATH = "C" + ":" + "\\" + "Users\\x"
BAD_WORD = "Super" + "powers"

# (case, mutation, expected codes)
CASES = [
    ("bad-json", _set(".claude-plugin/plugin.json", "{"), ["V-MANIFEST"]),
    ("version-mismatch", _set("plugin.json", json.dumps({"name": NAME, "version": "0.2.0", "description": DESCRIPTION})), ["V-MANIFEST"]),
    ("unknown-skill", _set("skills/making-coffee/SKILL.md", skill_md(name="making-coffee")), ["V-ROSTER"]),
    ("name-mismatch", _sub(KSKILL, "name: using-hephaestus", "name: using-heph"), ["V-FRONTMATTER"]),
    ("desc-prefix", _sub(KSKILL, "description: Use when starting any engineering task.", "description: Helps with SDLC"), ["V-DESCRIPTION"]),
    ("missing-section", _sub(KSKILL, "## Red flags\n", ""), ["V-SECTIONS"]),
    ("over-budget", _edit(KSKILL, lambda t: t + "\n" + "word " * 401 + "\n"), ["V-WORDS"]),
    ("wrong-prefix", _sub(KSKILL, "- **KRN-01** Example rule.", "- **DSC-01** x"), ["V-RULE-PREFIX"]),
    ("dup-rule", _set(DSKILL, skill_md(name="discovering-requirements", gates="- **KRN-01** x")), ["V-RULE-DUP", "V-RULE-PREFIX"]),
    ("bad-xref", _sub(KSKILL, "`discovering-requirements`", "`writing-novels`"), ["V-XREF"]),
    ("copy-drift", _set("skills/discovering-requirements/scripts/hephaestus_check.py", "# changed\n"), ["V-COPY-DRIFT"]),
    ("template-heading", _sub(DTMPL, "## Problem\n", ""), ["V-TEMPLATE"]),
    ("template-key", _sub(DTMPL, "status: draft\n", "status: draft\nowner: me\n"), ["V-TEMPLATE"]),
    ("context-missing", _ctx_only, ["V-CONTEXT-TEMPLATE"]),
    ("machine-path", _edit(KSKILL, lambda t: t + f"\nSee {BAD_PATH}.\n"), ["V-MACHINE-PATH"]),
    ("forbidden", _edit(KSKILL, lambda t: t + f"\nMentions {BAD_WORD}.\n"), ["V-FORBIDDEN"]),
]


def run_self_tests() -> int:
    failures: list[str] = []
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp) / "good"
        build_good_package(base)
        good = validate(base)
        if good:
            failures.append("good package: unexpected violations: " + "; ".join(f"{x['code']} {x['path']}" for x in good))
        for name, mutate, expected in CASES:
            work = Path(tmp) / name
            shutil.copytree(base, work)
            mutate(work)
            codes = {x["code"] for x in validate(work)}
            missing = [c for c in expected if c not in codes]
            if missing:
                failures.append(f"{name}: expected {missing}, got {sorted(codes)}")
    if failures:
        for f in failures:
            print("SELF-TEST FAIL", f)
        return 1
    print(f"SELF-TEST PASS ({len(CASES)} cases)")
    return 0


# ---------------------------------------------------------------- CLI

def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description="Validate the hephaestus plugin package.")
    ap.add_argument("--root", help="package directory (default: parent of scripts/)")
    ap.add_argument("--json", action="store_true", help="machine-readable output")
    ap.add_argument("--self-test", action="store_true", help="run the validator against generated fixtures")
    args = ap.parse_args(argv)
    if args.self_test:
        return run_self_tests()
    root = Path(args.root) if args.root else Path(__file__).resolve().parent.parent
    if not root.is_dir():
        print(f"usage error: --root is not a directory: {root}", file=sys.stderr)
        return 2
    violations = validate(root)
    if args.json:
        print(json.dumps({"ok": not violations, "violations": violations}, indent=2))
    else:
        for x in violations:
            print(f"FAIL {x['code']} {x['path']}: {x['message']}")
        print("RESULT: PASS" if not violations else f"RESULT: FAIL ({len(violations)} violations)")
    return 1 if violations else 0


if __name__ == "__main__":
    sys.exit(main())
