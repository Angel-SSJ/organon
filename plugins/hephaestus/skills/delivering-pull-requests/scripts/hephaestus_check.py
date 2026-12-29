# hephaestus_check.py — canonical copy. Edit only here; copies are synced by the orchestrator.
"""Deterministic, read-only checker for docs/hephaestus artifacts.

Commands: links | gate design|plan|pr|worktree-remove | freshness. Exit 0 pass, 1 violations, 2 usage error.
Python 3.10+, standard library only. Never writes files.
"""
import argparse
import json
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlparse

CONTEXT_NAMES = ["ARCHITECTURE", "DESIGN-PATTERNS", "GUARDRAILS", "CONVENTIONS", "TECH-STACK", "DATA-MODEL",
                 "INTEGRATIONS", "TESTING", "OPERATIONS", "GLOSSARY", "CURRENT-STATUS"]
REQUIRED_LINKS = {"design": ["discovery"], "adr": ["design"], "plan": ["design", "matrix"],
                  "backlog": ["design", "matrix"], "orchestration": ["design", "backlogs", "matrix"],
                  "matrix": ["discovery"], "results": ["matrix"]}
MATRIX_BACK_KEYS = ("plan", "backlog", "orchestration")
BACK_KEY_FOR = {"plan": ("plan", "backlog"), "backlog": ("plan", "backlog"), "orchestration": ("orchestration",)}
APPROVED_STATES = {"approved", "in-progress", "done"}
RESULT_VALUES = {"pass", "fail", "waived"}


class FrontMatterError(ValueError):
    pass


class _Usage(Exception):
    pass


# --------------------------------------------------------------------------- front-matter

_KV = re.compile(r"^(\s*)([A-Za-z0-9_.-]+):\s*(.*?)\s*$")


def _unquote(v):
    return v[1:-1] if len(v) >= 2 and v[0] == v[-1] and v[0] in "\"'" else v


def _scalar(v, lineno):
    v = re.sub(r"\s+#.*$", "", v).strip()
    if v.startswith("["):
        if not v.endswith("]"):
            raise FrontMatterError(f"line {lineno}: unterminated inline list")
        return [_unquote(i.strip()) for i in v[1:-1].split(",") if i.strip()]
    return _unquote(v)


def parse_front_matter(text):
    """Return (meta, body). Subset: 'key: value' scalars, one nested mapping under a bare 'key:'
    (indented lines; used for 'links:'), inline lists '[a, b]'. Raises FrontMatterError."""
    lines = text.replace("\r\n", "\n").split("\n")
    if lines[0].rstrip() != "---":
        raise FrontMatterError("no front-matter block")
    end = next((i for i in range(1, len(lines)) if lines[i].rstrip() == "---"), None)
    if end is None:
        raise FrontMatterError("front-matter block is not closed")
    meta, current = {}, None
    for n, line in enumerate(lines[1:end], start=2):
        if not line.strip() or line.lstrip().startswith("#"):
            continue
        m = _KV.match(line)
        if not m:
            raise FrontMatterError(f"line {n}: expected 'key: value'")
        indent, key, val = m.groups()
        if indent:
            if current is None:
                raise FrontMatterError(f"line {n}: indented line outside a mapping")
            current[key] = _scalar(val, n)
        elif val == "":
            meta[key] = current = {}
        else:
            meta[key] = _scalar(val, n)
            current = None
    return meta, "\n".join(lines[end + 1:])


# --------------------------------------------------------------------------- markdown tables and blocks

_SEP = re.compile(r"^\|?\s*:?-+:?\s*(\|\s*:?-+:?\s*)*\|?$")
_HEADING = re.compile(r"^#{1,3}\s", re.M)
_REQ_BLOCK = re.compile(r"^###\s+((?:REQ|NFR)-\d{2})\b[^\n]*(?:\n|$)", re.M)


def _cells(line):
    s = line.strip()
    s = s[1:] if s.startswith("|") else s
    s = s[:-1] if s.endswith("|") else s
    return [c.strip() for c in s.split("|")]


def tables(body):
    """All Markdown tables in body as (header_cells, [row_cells])."""
    lines, i, found = body.split("\n"), 0, []
    while i < len(lines) - 1:
        if lines[i].lstrip().startswith("|") and _SEP.match(lines[i + 1].strip()):
            header, rows = _cells(lines[i]), []
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                rows.append(_cells(lines[i]))
                i += 1
            found.append((header, rows))
        else:
            i += 1
    return found


def matrix_rows(body):
    """[(tc, {covered ids})] from the I-5 MATRIX table, or None when there is no such table."""
    for header, rows in tables(body):
        if header and header[0] == "TC" and "Covers" in header:
            ci = header.index("Covers")
            return [(r[0], {x.strip() for x in (r[ci] if ci < len(r) else "").split(",") if x.strip()})
                    for r in rows if r and r[0]]
    return None


def results_rows(body):
    """[(tc, result, reason)] from the I-5 RESULTS table, or None when there is no such table."""
    for header, rows in tables(body):
        if header == ["TC", "Result", "Reason"]:
            return [(r[0], r[1].lower() if len(r) > 1 else "", r[2] if len(r) > 2 else "")
                    for r in rows if r and r[0]]
    return None


def req_blocks(body):
    """{REQ-NN|NFR-NN: block text}; a block ends at the next '#', '##' or '###' heading (I-4)."""
    out = {}
    for m in _REQ_BLOCK.finditer(body):
        nxt = _HEADING.search(body, m.end())
        out[m.group(1)] = body[m.end(): nxt.start() if nxt else len(body)]
    return out


# --------------------------------------------------------------------------- artifact loading

class Art:
    def __init__(self, path, meta, body):
        self.path, self.meta, self.body = path, meta, body

    @property
    def type(self):
        return self.meta.get("type")

    @property
    def links(self):
        links = self.meta.get("links")
        return links if isinstance(links, dict) else {}

    def link(self, key):
        v = self.links.get(key)
        return v if isinstance(v, list) else ([v] if v else [])

    def resolve(self, rel):
        return (self.path.parent / rel).resolve()


class Ctx:
    """Collects violations (deduplicated) and caches parsed files."""

    def __init__(self):
        self.out, self._seen, self._cache = [], set(), {}

    def add(self, code, path, message):
        key = (code, str(path), message)
        if key not in self._seen:
            self._seen.add(key)
            self.out.append({"code": code, "path": Path(path).as_posix() if path != "" else "", "message": message})

    def load(self, path, strict=True):
        """Parsed Art or None. Malformed front-matter is always E-PARSE; a file with no
        front-matter block is E-PARSE only when strict (a linked or gated file)."""
        path = Path(path).resolve()
        if path not in self._cache:
            try:
                text = path.read_text(encoding="utf-8-sig")
                try:
                    meta, body = parse_front_matter(text)
                    self._cache[path] = ("art", Art(path, meta, body))
                except FrontMatterError as e:
                    kind = "none" if text.replace("\r\n", "\n").split("\n")[0].rstrip() != "---" else "err"
                    self._cache[path] = (kind, f"front-matter: {e}")
            except (OSError, UnicodeDecodeError) as e:
                self._cache[path] = ("err", f"unreadable: {e}")
        kind, val = self._cache[path]
        if kind == "art":
            return val
        if kind == "err" or strict:
            self.add("E-PARSE", path, val)
        return None

    def follow(self, art, key):
        """First existing file linked by art.links[key], loaded; else None."""
        for rel in art.link(key)[:1]:
            p = art.resolve(rel)
            if p.is_file():
                return self.load(p)
        return None


# --------------------------------------------------------------------------- shared checks

_WAIVER = re.compile(r"^## Waiver[ \t]*\n+(?!#)\S", re.M)


def check_approved(ctx, art, label):
    if art.meta.get("status") == "waived":
        waived = art.meta.get("waived")
        if not isinstance(waived, str) or not waived or not _WAIVER.search(art.body):
            ctx.add("E-WAIVER-RECORD", art.path,
                    f"waived {label} needs a 'waived' date and a '## Waiver' section quoting the user")
        return
    approved = art.meta.get("approved")
    if art.meta.get("status") not in APPROVED_STATES or not isinstance(approved, str) or not approved:
        ctx.add("E-NOT-APPROVED", art.path,
                f"{label} needs status approved|in-progress|done and an 'approved' date "
                f"(status: {art.meta.get('status')!r}, approved: {approved or None!r})")


def check_links(ctx, art):
    t = art.type
    for key in REQUIRED_LINKS.get(t, []):
        if not art.link(key):
            ctx.add("E-LINK-MISSING", art.path, f"{t} requires links.{key}")
    if t == "matrix" and not any(art.link(k) for k in MATRIX_BACK_KEYS):
        ctx.add("E-LINK-MISSING", art.path, "matrix requires one of links.plan, links.backlog, links.orchestration")
    for key in art.links:
        for rel in art.link(key):
            if not art.resolve(rel).exists():
                ctx.add("E-LINK-BROKEN", art.path, f"links.{key} -> {rel} does not exist")


def check_backlink(ctx, art):
    """plan/backlog/orchestration <-> matrix must point at each other. Returns the matrix Art or None."""
    m = ctx.follow(art, "matrix")
    if m is None:
        return None
    back = {m.resolve(rel) for k in BACK_KEY_FOR[art.type] for rel in m.link(k)}
    if art.path not in back:
        ctx.add("E-LINK-ONEWAY", art.path,
                f"links.matrix -> {m.path.name}, but that matrix does not link back to this {art.type}")
    return m


def _covered(m):
    return set().union(*(c for _, c in (matrix_rows(m.body) or [])))


def check_coverage(ctx, art, mart):
    """Every REQ/NFR of the discovery must appear in the matrix (orchestration: in the union of its
    backlogs' matrices plus its own)."""
    discovery = None
    for source in (mart, ctx.follow(art, "design")):
        discovery = ctx.follow(source, "discovery") if source else None
        if discovery:
            break
    if discovery is None:
        return
    covered = _covered(mart)
    if art.type == "orchestration":
        for rel in art.link("backlogs"):
            b = ctx.load(art.resolve(rel)) if art.resolve(rel).is_file() else None
            bm = ctx.follow(b, "matrix") if b else None
            covered |= _covered(bm) if bm else set()
    missing = sorted(set(req_blocks(discovery.body)) - covered)
    if missing:
        ctx.add("E-COVERAGE", mart.path, f"{art.path.name}: not covered by any matrix row: {', '.join(missing)}")


# --------------------------------------------------------------------------- commands

def cmd_links(ctx, root):
    arts = []
    for p in sorted(root.rglob("*.md")):
        a = ctx.load(p, strict=False) if p.is_file() else None
        if a and "type" in a.meta:
            arts.append(a)
    for a in arts:
        check_links(ctx, a)
        if a.type in BACK_KEY_FOR:
            m = check_backlink(ctx, a)
            if m and a.type != "backlog":
                check_coverage(ctx, a, m)
        elif a.type == "results":
            m, rows = ctx.follow(a, "matrix"), results_rows(a.body)
            mrows = matrix_rows(m.body) if m else None
            if rows is not None and mrows is not None:
                known = {tc for tc, _ in mrows}
                for tc, _, _ in rows:
                    if tc not in known:
                        ctx.add("E-RESULT-ORPHAN", a.path, f"{tc} is not a TC of {m.path.name}")


def gate_design(ctx, art):
    check_approved(ctx, art, "discovery")
    for rid, block in req_blocks(art.body).items():
        lines = [x.strip() for x in block.split("\n")]
        if rid.startswith("REQ"):
            if not any(x.startswith("**Acceptance:**") and all(w in x for w in ("Given", "When", "Then"))
                       for x in lines):
                ctx.add("E-NO-ACCEPTANCE", art.path, f"{rid} needs an '**Acceptance:**' line with Given, When and Then")
        elif not any(x.startswith("**Measure:**") and x[len("**Measure:**"):].strip() for x in lines):
            ctx.add("E-NO-ACCEPTANCE", art.path, f"{rid} needs a '**Measure:**' line")


def _ownership_conflicts(body):
    """Return [(front1, front2, overlap_desc)] for duplicate or prefix-overlapping paths in ## Ownership."""
    m = re.search(r"^## Ownership[ \t]*$", body, re.M)
    if not m:
        return []
    nxt = re.search(r"^#{1,2}\s", body[m.end():], re.M)
    section = body[m.end(): m.end() + nxt.start()] if nxt else body[m.end():]
    claims = []
    for header, rows in tables(section):
        if "Front" in header and "Owns" in header:
            fi, oi = header.index("Front"), header.index("Owns")
            for r in rows:
                front = r[fi].strip().strip("`") if fi < len(r) else ""
                owns = r[oi] if oi < len(r) else ""
                if not front:
                    continue
                for raw in owns.split(","):
                    item = raw.strip().strip("`").strip().replace("\\", "/")
                    if not item:
                        continue
                    norm = item
                    while norm.endswith("/") or norm.endswith("/**"):
                        norm = norm[:-3] if norm.endswith("/**") else norm[:-1]
                    claims.append((front, item, norm))
            break
    conflicts, seen = [], set()
    for i, (f1, raw1, p1) in enumerate(claims):
        for f2, raw2, p2 in claims[i + 1:]:
            if f1 == f2:
                continue
            overlap = (
                p1 == p2
                or not p1
                or not p2
                or p2.startswith(p1 + "/")
                or p1.startswith(p2 + "/")
            )
            if overlap:
                key = tuple(sorted((f1, f2))) + (min(p1, p2), max(p1, p2))
                if key not in seen:
                    seen.add(key)
                    desc = raw1 if raw1 == raw2 else f"{raw1} vs {raw2}"
                    conflicts.append((f1, f2, desc))
    return conflicts


def _check_orchestration_plan(ctx, art):
    if not art.link("backlogs"):
        ctx.add("E-LINK-MISSING", art.path, "orchestration requires links.backlogs")
    else:
        for rel in art.link("backlogs"):
            bp = art.resolve(rel)
            if not bp.is_file():
                ctx.add("E-LINK-BROKEN", art.path, f"links.backlogs -> {rel} does not exist")
                continue
            b = ctx.load(bp)
            if not b:
                continue
            if not b.link("matrix") or not b.resolve(b.link("matrix")[0]).is_file():
                ctx.add("E-NO-MATRIX", b.path, "links.matrix is missing or points to a file that does not exist")
            else:
                check_backlink(ctx, b)
    for f1, f2, desc in _ownership_conflicts(art.body):
        ctx.add("E-OWNERSHIP-CONFLICT", art.path, f"ownership conflict between {f1!r} and {f2!r}: {desc}")


def gate_plan(ctx, art):
    if not art.link("design"):
        ctx.add("E-LINK-MISSING", art.path, f"{art.type} requires links.design")
    elif not art.resolve(art.link("design")[0]).is_file():
        ctx.add("E-LINK-BROKEN", art.path, f"links.design -> {art.link('design')[0]} does not exist")
    else:
        design = ctx.follow(art, "design")
        if design:
            check_approved(ctx, design, "linked design")
    if art.type == "orchestration":
        _check_orchestration_plan(ctx, art)
    if not art.link("matrix") or not art.resolve(art.link("matrix")[0]).is_file():
        ctx.add("E-NO-MATRIX", art.path, "links.matrix is missing or points to a file that does not exist")
        return
    if art.type not in BACK_KEY_FOR:
        return
    m = check_backlink(ctx, art)
    if m and art.type != "backlog":
        check_coverage(ctx, art, m)


def _check_matrix_results(ctx, matrix):
    rows = matrix_rows(matrix.body)
    if rows is None:
        ctx.add("E-PARSE", matrix.path, "no table with a 'TC' first column and a 'Covers' column")
        rows = []
    rpath = matrix.path.parent / "RESULTS.md"
    if not rpath.is_file():
        ctx.add("E-NO-RESULTS", matrix.path, "RESULTS.md does not exist next to this matrix")
        return
    results = ctx.load(rpath)
    if results is None:
        return
    got = results_rows(results.body) or []
    for tc, _ in rows:
        if not any(t == tc and r in RESULT_VALUES for t, r, _ in got):
            ctx.add("E-RESULT-MISSING", rpath, f"{tc} has no pass|fail|waived row")
    for tc, result, reason in got:
        if result == "fail":
            ctx.add("E-RESULT-FAIL", rpath, f"{tc} failed" + (f": {reason}" if reason else ""))
        elif result == "waived" and not reason:
            ctx.add("E-WAIVER-REASON", rpath, f"{tc} is waived without a reason")


def gate_pr(ctx, art):
    if art.type == "matrix":
        _check_matrix_results(ctx, art)
        return
    if art.type != "orchestration":
        ctx.add("E-PARSE", art.path, "gate pr expects a matrix or orchestration artifact")
        return
    matrices = {}
    if not art.link("backlogs"):
        ctx.add("E-LINK-MISSING", art.path, "orchestration requires links.backlogs")
    else:
        for rel in art.link("backlogs"):
            bp = art.resolve(rel)
            if not bp.is_file():
                ctx.add("E-LINK-BROKEN", art.path, f"links.backlogs -> {rel} does not exist")
                continue
            b = ctx.load(bp)
            if not b:
                continue
            if not b.link("matrix") or not b.resolve(b.link("matrix")[0]).is_file():
                ctx.add("E-NO-MATRIX", b.path, "links.matrix is missing or points to a file that does not exist")
            else:
                bm = ctx.load(b.resolve(b.link("matrix")[0]))
                if bm:
                    matrices.setdefault(bm.path, bm)
    if not art.link("matrix") or not art.resolve(art.link("matrix")[0]).is_file():
        ctx.add("E-NO-MATRIX", art.path, "links.matrix is missing or points to a file that does not exist")
    else:
        im = ctx.load(art.resolve(art.link("matrix")[0]))
        if im:
            matrices.setdefault(im.path, im)
    for m in matrices.values():
        _check_matrix_results(ctx, m)


_MARKER = re.compile(r"<!--\s*hephaestus:begin\b(?P<attrs>[^>]*?)-->")


def _git(repo, *args):
    try:
        return subprocess.run(["git", "-c", "core.quotepath=off", *args], cwd=repo, capture_output=True,
                              text=True, encoding="utf-8", errors="replace")
    except (OSError, ValueError):
        return None


def _run_cli(repo, cmd, *args):
    try:
        return subprocess.run([cmd, *args], cwd=repo, capture_output=True, text=True,
                              encoding="utf-8", errors="replace")
    except (OSError, ValueError):
        return None


def _detect_forge(remote_url, override=None):
    if override:
        return override
    url = (remote_url or "").strip()
    if not url:
        return None
    if "://" in url:
        host = urlparse(url).hostname or ""
    else:
        left = url.split(":", 1)[0]
        host = left.rsplit("@", 1)[-1]
    host = host.lower()
    if "github" in host:
        return "github"
    if "gitlab" in host:
        return "gitlab"
    return None


def gate_worktree_remove(ctx, worktree, remote, provider=None):
    inside = _git(worktree, "rev-parse", "--is-inside-work-tree")
    if _out(inside).strip() != "true":
        ctx.add("E-NOT-WORKTREE", worktree, "not inside a git work tree")
        return
    gd = _out(_git(worktree, "rev-parse", "--git-dir")).strip()
    gcd = _out(_git(worktree, "rev-parse", "--git-common-dir")).strip()
    super_wt = _out(_git(worktree, "rev-parse", "--show-superproject-working-tree")).strip()
    if not gd or not gcd or (worktree / gd).resolve() == (worktree / gcd).resolve() or super_wt:
        ctx.add("E-NOT-WORKTREE", worktree, "path is not a linked git worktree (main checkout or submodule)")
        return

    branch = _out(_git(worktree, "branch", "--show-current")).strip()
    if not branch:
        ctx.add("E-DETACHED-HEAD", worktree, "worktree is on a detached HEAD")
    elif branch.startswith("spike/"):
        ctx.add("E-SPIKE-NO-REMOVE", worktree, f"spike branch {branch!r} must not be removed by an agent")

    status = _out(_git(worktree, "status", "--porcelain", "-uall"))
    if status.strip():
        entries = [ln[3:].strip() if len(ln) > 3 else ln.strip() for ln in status.splitlines() if ln.strip()]
        shown = ", ".join(entries[:10]) + (f" (+{len(entries) - 10} more)" if len(entries) > 10 else "")
        ctx.add("E-WORKTREE-DIRTY", worktree, f"uncommitted or untracked files: {shown}")

    if not branch:
        return

    head_sha = _out(_git(worktree, "rev-parse", "HEAD")).strip()
    ls_out = _out(_git(worktree, "ls-remote", "--heads", remote, branch)).strip()
    remote_sha = ls_out.split()[0] if ls_out else ""
    if not head_sha or not remote_sha or head_sha != remote_sha:
        ctx.add("E-NOT-PUSHED", worktree, f"branch {branch!r} is missing on {remote!r} or has unpushed commits")

    remote_url = _out(_git(worktree, "remote", "get-url", remote)).strip()
    forge = _detect_forge(remote_url, provider)
    if forge is None:
        ctx.add("E-FORGE-UNKNOWN", worktree,
                f"unrecognized forge host for {remote!r} ({remote_url or 'empty'}); pass --provider github|gitlab")
        return
    if forge == "github":
        res = _run_cli(worktree, "gh", "pr", "list", "--head", branch, "--state", "open", "--json", "number,url")
        cli_name, item_label = "gh", "PR"
    else:
        res = _run_cli(worktree, "glab", "mr", "list", "--source-branch", branch, "--output", "json")
        cli_name, item_label = "glab", "MR"
    if res is None or res.returncode != 0:
        ctx.add("E-FORGE-CLI-UNAVAILABLE", worktree, f"{cli_name} CLI is unavailable or exited non-zero")
        return
    try:
        items = json.loads(res.stdout or "[]")
    except ValueError:
        ctx.add("E-FORGE-CLI-UNAVAILABLE", worktree, f"{cli_name} returned invalid JSON")
        return
    if not isinstance(items, list):
        ctx.add("E-FORGE-CLI-UNAVAILABLE", worktree, f"{cli_name} returned unexpected JSON payload")
        return
    if not items:
        ctx.add("E-NO-OPEN-PR", worktree, f"no open {item_label} found for branch {branch!r}")


def _out(p):
    return p.stdout if p is not None and p.returncode == 0 else ""


def _counted_commits(repo, prefix, ignored, sha, date):
    """(count, changed paths) of commits since the survey that touch something other than context files."""
    anc = _git(repo, "merge-base", "--is-ancestor", sha, "HEAD") if re.fullmatch(r"[0-9a-fA-F]{4,64}", sha) else None
    span = [f"{sha}..HEAD"] if anc is not None and anc.returncode == 0 else [f"--since={date}T00:00:00", "HEAD"]
    count, paths = 0, []
    for c in _out(_git(repo, "rev-list", *span)).split():
        rel = [f for f in _out(_git(repo, "show", "--name-only", "--format=", c)).splitlines()
               if f and f not in ignored and not f.startswith(prefix + "docs/hephaestus/")]
        if rel:
            count += 1
            paths += [f for f in rel if f not in paths]
    return count, paths


def cmd_freshness(ctx, repo, max_commits):
    inside = _git(repo, "rev-parse", "--is-inside-work-tree")
    if _out(inside).strip() != "true":
        ctx.add("E-NO-GIT", repo, "not inside a git work tree")
        return
    prefix = _out(_git(repo, "rev-parse", "--show-prefix")).strip()
    ignored = {prefix + n + s for n in CONTEXT_NAMES for s in (".md", ".hephaestus.md")}
    baselines = set()
    for name in CONTEXT_NAMES:
        p = repo / f"{name}.hephaestus.md"
        p = p if p.is_file() else repo / f"{name}.md"
        if not p.is_file():
            ctx.add("E-CTX-MISSING", repo / f"{name}.md", f"{name}.md (or {name}.hephaestus.md) is missing")
            continue
        try:
            m = _MARKER.search(p.read_text(encoding="utf-8-sig"))
        except (OSError, UnicodeDecodeError):
            m = None
        attrs = m.group("attrs") if m else ""
        sha, date = re.search(r"\bsurveyed=(\S+)", attrs), re.search(r"\bdate=(\d{4}-\d{2}-\d{2})", attrs)
        if not (sha and date):
            ctx.add("E-MARKER-MISSING", p, "no 'hephaestus:begin' marker with surveyed= and date=")
        else:
            baselines.add((sha.group(1), date.group(1)))
    # the stalest marker governs when files were surveyed at different points
    worst = max((_counted_commits(repo, prefix, ignored, s, d) + (s, d) for s, d in sorted(baselines)),
                default=None, key=lambda r: r[0])
    if worst and worst[0] > max_commits:
        count, paths, sha, date = worst
        ctx.add("E-STALE", repo, f"{count} commits touching non-context paths since survey ({sha[:12]}, {date}); "
                                 f"max is {max_commits}; changed paths: {', '.join(paths[:20])}")


# --------------------------------------------------------------------------- CLI

class _Parser(argparse.ArgumentParser):
    def error(self, message):
        raise _Usage(message)


def _parser():
    p = _Parser(prog="hephaestus_check.py", description="Deterministic checker for docs/hephaestus artifacts.")
    sub = p.add_subparsers(dest="command", required=True)
    links = sub.add_parser("links")
    links.add_argument("--root", default="docs/hephaestus")
    gate = sub.add_parser("gate").add_subparsers(dest="gate", required=True)
    gates = [gate.add_parser(n) for n in ("design", "plan", "pr")]
    for g in gates:
        g.add_argument("--artifact", required=True)
    wtr = gate.add_parser("worktree-remove")
    wtr.add_argument("--worktree", required=True)
    wtr.add_argument("--remote", default="origin")
    wtr.add_argument("--provider", choices=("github", "gitlab"), default=None)
    fresh = sub.add_parser("freshness")
    fresh.add_argument("--repo", default=".")
    fresh.add_argument("--max-commits", type=int, default=30)
    for leaf in (links, fresh, *gates, wtr):
        leaf.add_argument("--json", action="store_true")
    return p


def _report(command, violations):
    return {"command": command, "ok": not violations, "violations": violations}


def run(argv):
    """Execute a command without printing. Returns (exit_code, report)."""
    try:
        args = _parser().parse_args(argv)
    except _Usage as e:
        return 2, _report(argv[0] if argv else "", [{"code": "E-USAGE", "path": "", "message": str(e)}])
    except SystemExit as e:  # argparse --help
        return int(e.code or 0), _report("help", [])
    ctx = Ctx()
    if args.command == "links":
        name, root = "links", Path(args.root).resolve()
        if not root.is_dir():
            return 2, _report(name, [{"code": "E-USAGE", "path": "", "message": f"--root is not a directory: {args.root}"}])
        cmd_links(ctx, root)
    elif args.command == "gate":
        name = f"gate {args.gate}"
        if args.gate == "worktree-remove":
            wt = Path(args.worktree).resolve()
            if not wt.is_dir():
                return 2, _report(name, [{"code": "E-USAGE", "path": "", "message": f"--worktree is not a directory: {args.worktree}"}])
            gate_worktree_remove(ctx, wt, args.remote, args.provider)
        else:
            target = Path(args.artifact).resolve()
            if not target.is_file():
                return 2, _report(name, [{"code": "E-USAGE", "path": "", "message": f"--artifact is not a file: {args.artifact}"}])
            art = ctx.load(target)
            if art:
                {"design": gate_design, "plan": gate_plan, "pr": gate_pr}[args.gate](ctx, art)
    else:
        name = "freshness"
        cmd_freshness(ctx, Path(args.repo).resolve(), args.max_commits)
    return (1 if ctx.out else 0), _report(name, ctx.out)


def main():
    argv = sys.argv[1:]
    code, report = run(argv)
    if "--json" in argv:
        print(json.dumps(report))
    else:
        for v in report["violations"]:
            print(f"FAIL {v['code']} {v['path'] or '-'}: {v['message']}")
        print("RESULT: PASS" if report["ok"] else f"RESULT: FAIL ({len(report['violations'])})")
    return code


if __name__ == "__main__":
    sys.exit(main())
