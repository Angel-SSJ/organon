import os, subprocess, sys, tempfile, textwrap, types, unittest
from pathlib import Path
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parents[1] / "skills" / "using-hephaestus" / "scripts"))
import hephaestus_check as hc  # noqa: E402

CONTEXT = ["ARCHITECTURE", "DESIGN-PATTERNS", "GUARDRAILS", "CONVENTIONS", "TECH-STACK", "DATA-MODEL",
           "INTEGRATIONS", "TESTING", "OPERATIONS", "GLOSSARY", "CURRENT-STATUS"]

DISCOVERY = """---
id: DISCOVERY-x
type: discovery
status: approved
created: 2026-12-15
approved: 2026-12-15
---
## Requirements
### REQ-01 Retry
**Acceptance:** Given a failed charge When the user retries Then the charge succeeds
### REQ-02 Notify
**Acceptance:** Given a success When it completes Then an email is sent
## Non-functional requirements
### NFR-01 Latency
**Measure:** p95 under 300 ms
"""

def fm(type_, **links):
    lines = ["---", f"id: {type_.upper()}-x", f"type: {type_}", "status: approved",
             "created: 2026-12-15", "approved: 2026-12-15"]
    if links:
        lines.append("links:")
        for k, v in links.items():
            lines.append(f"  {k}: {v}")
    return "\n".join(lines + ["---", ""])

def matrix(back_key, back, covers):
    rows = "\n".join(f"| TC-{i+1:02d} | {c} | do | ok |" for i, c in enumerate(covers))
    return fm("matrix", discovery="../../specs/s/DISCOVERY.md", **{back_key: back}) + \
        "| TC | Covers | Procedure | Expected |\n|---|---|---|---|\n" + rows + "\n"

def write(root: Path, files: dict):
    for rel, text in files.items():
        p = root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(textwrap.dedent(text), encoding="utf-8")

def feature_tree(**over):
    files = {
        "specs/s/DISCOVERY.md": DISCOVERY,
        "specs/s/DESIGN.md": fm("design", discovery="DISCOVERY.md") + "## Summary\n",
        "plans/p/PLAN.md": fm("plan", design="../../specs/s/DESIGN.md", matrix="../../qa/m/MATRIX.md") + "### T-01 Do\n",
        "qa/m/MATRIX.md": matrix("plan", "../../plans/p/PLAN.md", ["REQ-01, NFR-01", "REQ-02"]),
    }
    files.update(over)
    return files

class Base(unittest.TestCase):
    def setUp(self):
        self._tmp = tempfile.TemporaryDirectory()
        self.root = Path(self._tmp.name)
    def tearDown(self):
        self._tmp.cleanup()
    def codes(self, argv):
        code, report = hc.run(argv)
        return code, {v["code"] for v in report["violations"]}

class FrontMatter(Base):
    def test_scalars_links_lists(self):
        meta, body = hc.parse_front_matter("---\ntype: plan\nlinks:\n  design: a.md\n  backlogs: [x.md, y.md]\n---\nBody\n")
        self.assertEqual(meta["type"], "plan")
        self.assertEqual(meta["links"]["design"], "a.md")
        self.assertEqual(meta["links"]["backlogs"], ["x.md", "y.md"])
        self.assertEqual(body.strip(), "Body")
    def test_missing_block_raises(self):
        with self.assertRaises(hc.FrontMatterError):
            hc.parse_front_matter("# No front matter\n")

class Links(Base):
    def run_links(self, files):
        write(self.root, files)
        return self.codes(["links", "--root", str(self.root)])
    def test_good_tree_passes(self):
        self.assertEqual(self.run_links(feature_tree()), (0, set()))
    def test_missing_required_link(self):
        code, c = self.run_links(feature_tree(**{"plans/p/PLAN.md": fm("plan", design="../../specs/s/DESIGN.md")}))
        self.assertEqual(code, 1); self.assertIn("E-LINK-MISSING", c)
    def test_broken_link(self):
        code, c = self.run_links(feature_tree(**{"specs/s/DESIGN.md": fm("design", discovery="NOPE.md")}))
        self.assertIn("E-LINK-BROKEN", c)
    def test_one_way_link(self):
        other = {"plans/q/PLAN.md": fm("plan", design="../../specs/s/DESIGN.md", matrix="../../qa/m/MATRIX.md")}
        code, c = self.run_links(feature_tree(**other))
        self.assertIn("E-LINK-ONEWAY", c)
    def test_uncovered_requirement(self):
        code, c = self.run_links(feature_tree(**{"qa/m/MATRIX.md": matrix("plan", "../../plans/p/PLAN.md", ["REQ-01"])}))
        self.assertIn("E-COVERAGE", c)
    def test_orphan_result(self):
        res = fm("results", matrix="MATRIX.md") + "| TC | Result | Reason |\n|---|---|---|\n| TC-09 | pass | |\n"
        code, c = self.run_links(feature_tree(**{"qa/m/RESULTS.md": res}))
        self.assertIn("E-RESULT-ORPHAN", c)
    def test_parse_error(self):
        code, c = self.run_links(feature_tree(**{"specs/s/BAD.md": "---\ntype plan\n"}))
        self.assertIn("E-PARSE", c)
    def test_orchestration_union_coverage(self):
        files = {
            "specs/s/DISCOVERY.md": DISCOVERY,
            "specs/s/DESIGN.md": fm("design", discovery="DISCOVERY.md"),
            "plans/p/ORCHESTRATION.md": fm("orchestration", design="../../specs/s/DESIGN.md",
                                           backlogs="[a-backlog.md, b-backlog.md]", matrix="../../qa/int/MATRIX.md"),
            "plans/p/a-backlog.md": fm("backlog", design="../../specs/s/DESIGN.md", matrix="../../qa/a/MATRIX.md"),
            "plans/p/b-backlog.md": fm("backlog", design="../../specs/s/DESIGN.md", matrix="../../qa/b/MATRIX.md"),
            "qa/a/MATRIX.md": matrix("backlog", "../../plans/p/a-backlog.md", ["REQ-01"]),
            "qa/b/MATRIX.md": matrix("backlog", "../../plans/p/b-backlog.md", ["REQ-02"]),
            "qa/int/MATRIX.md": matrix("orchestration", "../../plans/p/ORCHESTRATION.md", ["NFR-01"]),
        }
        self.assertEqual(self.run_links(files), (0, set()))
        files["qa/int/MATRIX.md"] = matrix("orchestration", "../../plans/p/ORCHESTRATION.md", ["REQ-01"])
        self.assertIn("E-COVERAGE", self.run_links(files)[1])

class GateDesign(Base):
    def gate(self, text):
        write(self.root, {"DISCOVERY.md": text})
        return self.codes(["gate", "design", "--artifact", str(self.root / "DISCOVERY.md")])
    def test_approved_passes(self):
        self.assertEqual(self.gate(DISCOVERY), (0, set()))
    def test_draft_blocked(self):
        self.assertIn("E-NOT-APPROVED", self.gate(DISCOVERY.replace("status: approved", "status: draft"))[1])
    def test_missing_approved_date(self):
        self.assertIn("E-NOT-APPROVED", self.gate(DISCOVERY.replace("approved: 2026-12-15\n", ""))[1])
    def test_req_without_acceptance(self):
        bad = DISCOVERY.replace("**Acceptance:** Given a success When it completes Then an email is sent", "An email is sent")
        self.assertIn("E-NO-ACCEPTANCE", self.gate(bad)[1])
    def test_nfr_without_measure(self):
        self.assertIn("E-NO-ACCEPTANCE", self.gate(DISCOVERY.replace("**Measure:** p95 under 300 ms", "fast"))[1])
    def test_waived_passes(self):
        w = DISCOVERY.replace("status: approved\ncreated: 2026-12-15\napproved: 2026-12-15",
                              "status: waived\ncreated: 2026-12-15\nwaived: 2026-12-16")
        self.assertEqual(self.gate(w + "## Waiver\n> Skip discovery, I take responsibility.\n"), (0, set()))
    def test_waived_without_record_blocked(self):
        w = DISCOVERY.replace("status: approved", "status: waived").replace("approved: 2026-12-15", "waived: 2026-12-16")
        self.assertIn("E-WAIVER-RECORD", self.gate(w)[1])

class GatePlan(Base):
    def gate(self, files, target="plans/p/PLAN.md"):
        write(self.root, files)
        return self.codes(["gate", "plan", "--artifact", str(self.root / target)])
    def test_good_plan_passes(self):
        self.assertEqual(self.gate(feature_tree()), (0, set()))
    def test_unapproved_design(self):
        d = fm("design", discovery="DISCOVERY.md").replace("status: approved", "status: draft")
        self.assertIn("E-NOT-APPROVED", self.gate(feature_tree(**{"specs/s/DESIGN.md": d}))[1])
    def test_no_matrix(self):
        p = fm("plan", design="../../specs/s/DESIGN.md")
        self.assertIn("E-NO-MATRIX", self.gate(feature_tree(**{"plans/p/PLAN.md": p}))[1])
    def test_plan_coverage(self):
        m = matrix("plan", "../../plans/p/PLAN.md", ["REQ-01"])
        self.assertIn("E-COVERAGE", self.gate(feature_tree(**{"qa/m/MATRIX.md": m}))[1])

class GatePr(Base):
    def gate(self, results=None):
        files = feature_tree()
        if results is not None:
            files["qa/m/RESULTS.md"] = fm("results", matrix="MATRIX.md") + "| TC | Result | Reason |\n|---|---|---|\n" + results
        write(self.root, files)
        return self.codes(["gate", "pr", "--artifact", str(self.root / "qa/m/MATRIX.md")])
    def test_all_pass(self):
        self.assertEqual(self.gate("| TC-01 | pass | |\n| TC-02 | waived | out of scope |\n"), (0, set()))
    def test_no_results(self):
        self.assertIn("E-NO-RESULTS", self.gate()[1])
    def test_missing_row(self):
        self.assertIn("E-RESULT-MISSING", self.gate("| TC-01 | pass | |\n")[1])
    def test_failed_row(self):
        self.assertIn("E-RESULT-FAIL", self.gate("| TC-01 | fail | broke |\n| TC-02 | pass | |\n")[1])
    def test_waiver_without_reason(self):
        self.assertIn("E-WAIVER-REASON", self.gate("| TC-01 | pass | |\n| TC-02 | waived | |\n")[1])

def git(repo, *args):
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", *args], cwd=repo,
                          check=True, capture_output=True, text=True).stdout.strip()

class Freshness(Base):
    def init_repo(self, sha="SHA", date=None, skip=()):
        git(self.root, "init", "-q")
        for name in CONTEXT:
            if name in skip:
                continue
            (self.root / f"{name}.md").write_text("x\n", encoding="utf-8")
        git(self.root, "add", "-A"); git(self.root, "commit", "-q", "-m", "ctx")
        head = git(self.root, "rev-parse", "HEAD")
        d = date or git(self.root, "log", "-1", "--format=%cs")
        for name in CONTEXT:
            p = self.root / f"{name}.md"
            if p.exists():
                p.write_text(f"<!-- hephaestus:begin surveyed={head if sha == 'SHA' else sha} date={d} mode=init -->\n## X\n<!-- hephaestus:end -->\n", encoding="utf-8")
        git(self.root, "add", "-A"); git(self.root, "commit", "-q", "-m", "markers")
    def commit_code(self, n):
        for i in range(n):
            (self.root / f"src{i}.txt").write_text(str(i), encoding="utf-8")
            git(self.root, "add", "-A"); git(self.root, "commit", "-q", "-m", f"code {i}")
    def fresh(self, *extra):
        return self.codes(["freshness", "--repo", str(self.root), *extra])
    def test_not_git(self):
        self.assertIn("E-NO-GIT", self.fresh()[1])
    def test_fresh_passes(self):
        self.init_repo(); self.commit_code(2)
        self.assertEqual(self.fresh("--max-commits", "5"), (0, set()))
    def test_stale(self):
        self.init_repo(); self.commit_code(3)
        self.assertIn("E-STALE", self.fresh("--max-commits", "2")[1])
    def test_context_only_commits_not_counted(self):
        self.init_repo()
        for i in range(4):
            (self.root / "CURRENT-STATUS.md").write_text(
                (self.root / "CURRENT-STATUS.md").read_text(encoding="utf-8") + f"\n{i}\n", encoding="utf-8")
            git(self.root, "add", "-A"); git(self.root, "commit", "-q", "-m", f"status {i}")
        self.assertEqual(self.fresh("--max-commits", "1"), (0, set()))
    def test_missing_file(self):
        self.init_repo(skip=("GLOSSARY",))
        self.assertIn("E-CTX-MISSING", self.fresh()[1])
    def test_substitute_file_accepted(self):
        self.init_repo(skip=("TESTING",))
        (self.root / "TESTING.hephaestus.md").write_text(
            (self.root / "GLOSSARY.md").read_text(encoding="utf-8"), encoding="utf-8")
        self.assertEqual(self.fresh(), (0, set()))
    def test_missing_marker(self):
        self.init_repo()
        (self.root / "OPERATIONS.md").write_text("no marker\n", encoding="utf-8")
        self.assertIn("E-MARKER-MISSING", self.fresh()[1])
    def test_non_ancestor_falls_back_to_date(self):
        self.init_repo(sha="0" * 40); self.commit_code(2)
        self.assertIn("E-STALE", self.fresh("--max-commits", "1")[1])
        self.assertEqual(self.fresh("--max-commits", "5")[0], 0)

class Usage(Base):
    def test_unknown_command(self):
        self.assertEqual(hc.run(["explode"])[0], 2)


def _cp(stdout="", returncode=0, stderr=""):
    return types.SimpleNamespace(returncode=returncode, stdout=stdout, stderr=stderr)


def orch_tree(ownership="| Front | Owns |\n|---|---|\n| a | `src/a/**` |\n| b | `src/b/**` |\n", **over):
    files = {
        "specs/s/DISCOVERY.md": DISCOVERY,
        "specs/s/DESIGN.md": fm("design", discovery="DISCOVERY.md") + "## Summary\n",
        "plans/p/ORCHESTRATION.md": (
            fm("orchestration", design="../../specs/s/DESIGN.md",
               backlogs="[a-backlog.md, b-backlog.md]", matrix="../../qa/int/MATRIX.md")
            + "## Ownership\n\n" + ownership
        ),
        "plans/p/a-backlog.md": fm("backlog", design="../../specs/s/DESIGN.md", matrix="../../qa/a/MATRIX.md") + "### T-A-01 A\n",
        "plans/p/b-backlog.md": fm("backlog", design="../../specs/s/DESIGN.md", matrix="../../qa/b/MATRIX.md") + "### T-B-01 B\n",
        "qa/a/MATRIX.md": matrix("backlog", "../../plans/p/a-backlog.md", ["REQ-01"]),
        "qa/b/MATRIX.md": matrix("backlog", "../../plans/p/b-backlog.md", ["REQ-02"]),
        "qa/int/MATRIX.md": matrix("orchestration", "../../plans/p/ORCHESTRATION.md", ["NFR-01"]),
    }
    files.update(over)
    return files


class GateWorktreeRemove(Base):
    def _run_remove(self, git_map=None, cli_fn=None, extra=(), worktree=None):
        wt = worktree if worktree is not None else self.root
        defaults = {
            ("rev-parse", "--is-inside-work-tree"): _cp("true\n"),
            ("rev-parse", "--git-dir"): _cp(str(self.root / ".git-main" / "worktrees" / "wt") + "\n"),
            ("rev-parse", "--git-common-dir"): _cp(str(self.root / ".git-main") + "\n"),
            ("rev-parse", "--show-superproject-working-tree"): _cp(""),
            ("branch", "--show-current"): _cp("feat/x\n"),
            ("status", "--porcelain", "-uall"): _cp(""),
            ("rev-parse", "HEAD"): _cp("abc123def456\n"),
            ("ls-remote", "--heads", "origin", "feat/x"): _cp("abc123def456\trefs/heads/feat/x\n"),
            ("remote", "get-url", "origin"): _cp("git@github.com:org/repo.git\n"),
        }
        if git_map:
            defaults.update(git_map)

        def fake_git(repo, *args):
            return defaults.get(args, _cp("", returncode=1))

        if cli_fn is None:
            def cli_fn(repo, cmd, *args):
                if cmd == "gh":
                    return _cp('[{"number": 12, "url": "https://example/12"}]')
                return _cp('[{"iid": 7, "web_url": "https://gitlab.example/7"}]')

        with patch.object(hc, "_git", side_effect=fake_git), patch.object(hc, "_run_cli", side_effect=cli_fn):
            return self.codes(["gate", "worktree-remove", "--worktree", str(wt), *extra])

    def test_pass_github_clean_pushed_open_pr(self):
        self.assertEqual(self._run_remove(), (0, set()))

    def test_pass_gitlab_clean_pushed_open_mr(self):
        seen = []

        def cli(repo, cmd, *args):
            seen.append((cmd, args))
            return _cp('[{"iid": 7, "web_url": "https://gitlab.example/7"}]')

        code, codes = self._run_remove(
            git_map={("remote", "get-url", "origin"): _cp("https://gitlab.com/org/repo.git\n")},
            cli_fn=cli,
        )
        self.assertEqual((code, codes), (0, set()))
        self.assertEqual(seen, [("glab", ("mr", "list", "--source-branch", "feat/x", "--output", "json"))])

    def test_pass_custom_host_with_provider_override(self):
        seen = []

        def cli(repo, cmd, *args):
            seen.append(cmd)
            return _cp('[{"iid": 7, "web_url": "https://gitlab.example/7"}]')

        code, codes = self._run_remove(
            git_map={("remote", "get-url", "origin"): _cp("git@code.corp.internal:org/repo.git\n")},
            cli_fn=cli,
            extra=("--provider", "gitlab"),
        )
        self.assertEqual((code, codes), (0, set()))
        self.assertEqual(seen, ["glab"])

    def test_unknown_forge_host(self):
        code, codes = self._run_remove(
            git_map={("remote", "get-url", "origin"): _cp("git@code.corp.internal:org/repo.git\n")},
        )
        self.assertEqual((code, codes), (1, {"E-FORGE-UNKNOWN"}))

    def test_not_worktree_main_checkout(self):
        same = str(self.root / ".git") + "\n"
        code, codes = self._run_remove(
            git_map={
                ("rev-parse", "--git-dir"): _cp(same),
                ("rev-parse", "--git-common-dir"): _cp(same),
            },
        )
        self.assertEqual((code, codes), (1, {"E-NOT-WORKTREE"}))

    def test_not_worktree_submodule(self):
        code, codes = self._run_remove(
            git_map={
                ("rev-parse", "--show-superproject-working-tree"): _cp(str(self.root / "super") + "\n"),
            },
        )
        self.assertEqual((code, codes), (1, {"E-NOT-WORKTREE"}))

    def test_detached_head(self):
        code, codes = self._run_remove(git_map={("branch", "--show-current"): _cp("")})
        self.assertEqual(code, 1)
        self.assertIn("E-DETACHED-HEAD", codes)

    def test_spike_branch_forbidden(self):
        code, codes = self._run_remove(git_map={("branch", "--show-current"): _cp("spike/try-cache\n")})
        self.assertEqual(code, 1)
        self.assertIn("E-SPIKE-NO-REMOVE", codes)

    def test_dirty_worktree(self):
        with patch.object(hc, "_git", side_effect=lambda repo, *args: {
            ("rev-parse", "--is-inside-work-tree"): _cp("true\n"),
            ("rev-parse", "--git-dir"): _cp(str(self.root / ".git-main" / "worktrees" / "wt") + "\n"),
            ("rev-parse", "--git-common-dir"): _cp(str(self.root / ".git-main") + "\n"),
            ("rev-parse", "--show-superproject-working-tree"): _cp(""),
            ("branch", "--show-current"): _cp("feat/x\n"),
            ("status", "--porcelain", "-uall"): _cp("?? notes.txt\n"),
            ("rev-parse", "HEAD"): _cp("abc123def456\n"),
            ("ls-remote", "--heads", "origin", "feat/x"): _cp("abc123def456\trefs/heads/feat/x\n"),
            ("remote", "get-url", "origin"): _cp("git@github.com:org/repo.git\n"),
        }.get(args, _cp("", returncode=1))), patch.object(
            hc, "_run_cli", return_value=_cp('[{"number": 12, "url": "https://example/12"}]')
        ):
            code, report = hc.run(["gate", "worktree-remove", "--worktree", str(self.root)])
        self.assertEqual(code, 1)
        dirty = [v for v in report["violations"] if v["code"] == "E-WORKTREE-DIRTY"]
        self.assertTrue(dirty)
        self.assertIn("notes.txt", dirty[0]["message"])

    def test_not_pushed_missing_remote_and_ahead(self):
        for label, ls_out in (
            ("missing_remote", ""),
            ("ahead", "999999999999\trefs/heads/feat/x\n"),
        ):
            with self.subTest(label=label):
                code, codes = self._run_remove(
                    git_map={("ls-remote", "--heads", "origin", "feat/x"): _cp(ls_out)}
                )
                self.assertEqual(code, 1)
                self.assertIn("E-NOT-PUSHED", codes)

    def test_no_open_pr_github_and_gitlab(self):
        for label, remote_url in (
            ("github", "git@github.com:org/repo.git\n"),
            ("gitlab", "https://gitlab.com/org/repo.git\n"),
        ):
            with self.subTest(label=label):
                code, codes = self._run_remove(
                    git_map={("remote", "get-url", "origin"): _cp(remote_url)},
                    cli_fn=lambda repo, cmd, *args: _cp("[]"),
                )
                self.assertEqual(code, 1)
                self.assertIn("E-NO-OPEN-PR", codes)

    def test_forge_cli_unavailable(self):
        for label, ret in (("missing", None), ("nonzero", _cp("", returncode=1, stderr="auth error"))):
            with self.subTest(label=label):
                code, codes = self._run_remove(cli_fn=lambda repo, cmd, *args, r=ret: r)
                self.assertEqual(code, 1)
                self.assertIn("E-FORGE-CLI-UNAVAILABLE", codes)

    def test_usage_missing_dir(self):
        code, codes = self._run_remove(worktree=self.root / "does-not-exist")
        self.assertEqual(code, 2)
        self.assertIn("E-USAGE", codes)


class GatePlanOrchestration(Base):
    def gate(self, files, target="plans/p/ORCHESTRATION.md"):
        write(self.root, files)
        return self.codes(["gate", "plan", "--artifact", str(self.root / target)])

    def test_orchestration_passes_disjoint_ownership(self):
        self.assertEqual(self.gate(orch_tree()), (0, set()))

    def test_orchestration_missing_backlogs(self):
        orch = fm("orchestration", design="../../specs/s/DESIGN.md", matrix="../../qa/int/MATRIX.md")
        code, codes = self.gate(orch_tree(**{"plans/p/ORCHESTRATION.md": orch}))
        self.assertEqual(code, 1)
        self.assertIn("E-LINK-MISSING", codes)

    def test_orchestration_broken_backlog(self):
        orch = fm("orchestration", design="../../specs/s/DESIGN.md",
                  backlogs="[a-backlog.md, missing-backlog.md]", matrix="../../qa/int/MATRIX.md")
        code, codes = self.gate(orch_tree(**{"plans/p/ORCHESTRATION.md": orch}))
        self.assertEqual(code, 1)
        self.assertIn("E-LINK-BROKEN", codes)

    def test_orchestration_backlog_missing_matrix(self):
        b = fm("backlog", design="../../specs/s/DESIGN.md") + "### T-B-01 B\n"
        code, codes = self.gate(orch_tree(**{"plans/p/b-backlog.md": b}))
        self.assertEqual(code, 1)
        self.assertIn("E-NO-MATRIX", codes)

    def test_orchestration_backlog_oneway_matrix(self):
        m = matrix("backlog", "../../plans/p/a-backlog.md", ["REQ-02"])
        code, codes = self.gate(orch_tree(**{"qa/b/MATRIX.md": m}))
        self.assertEqual(code, 1)
        self.assertIn("E-LINK-ONEWAY", codes)

    def test_orchestration_ownership_duplicate(self):
        own = "| Front | Owns |\n|---|---|\n| a | `src/shared.py` |\n| b | `src/shared.py` |\n"
        code, codes = self.gate(orch_tree(ownership=own))
        self.assertEqual(code, 1)
        self.assertIn("E-OWNERSHIP-CONFLICT", codes)

    def test_orchestration_ownership_prefix_overlap(self):
        own = "| Front | Owns |\n|---|---|\n| a | `src/api/**` |\n| b | `src/api/routes.py` |\n"
        code, codes = self.gate(orch_tree(ownership=own))
        self.assertEqual(code, 1)
        self.assertIn("E-OWNERSHIP-CONFLICT", codes)


class GatePrOrchestration(Base):
    def _tree_with_results(self, a_res="| TC-01 | pass | |\n", b_res="| TC-01 | pass | |\n", int_res="| TC-01 | pass | |\n", **over):
        files = orch_tree(**over)
        if a_res is not None:
            files["qa/a/RESULTS.md"] = fm("results", matrix="MATRIX.md") + "| TC | Result | Reason |\n|---|---|---|\n" + a_res
        if b_res is not None:
            files["qa/b/RESULTS.md"] = fm("results", matrix="MATRIX.md") + "| TC | Result | Reason |\n|---|---|---|\n" + b_res
        if int_res is not None:
            files["qa/int/RESULTS.md"] = fm("results", matrix="MATRIX.md") + "| TC | Result | Reason |\n|---|---|---|\n" + int_res
        return files

    def gate(self, files, target="plans/p/ORCHESTRATION.md"):
        write(self.root, files)
        return self.codes(["gate", "pr", "--artifact", str(self.root / target)])

    def test_orchestration_all_results_pass(self):
        self.assertEqual(self.gate(self._tree_with_results()), (0, set()))

    def test_orchestration_backlog_missing_results(self):
        code, codes = self.gate(self._tree_with_results(b_res=None))
        self.assertEqual(code, 1)
        self.assertIn("E-NO-RESULTS", codes)

    def test_orchestration_backlog_fail(self):
        code, codes = self.gate(self._tree_with_results(a_res="| TC-01 | fail | regression |\n"))
        self.assertEqual(code, 1)
        self.assertIn("E-RESULT-FAIL", codes)

    def test_orchestration_integration_waiver_no_reason(self):
        code, codes = self.gate(self._tree_with_results(int_res="| TC-01 | waived | |\n"))
        self.assertEqual(code, 1)
        self.assertIn("E-WAIVER-REASON", codes)

    def test_orchestration_missing_backlogs_or_matrix(self):
        orch_no_backlogs = fm("orchestration", design="../../specs/s/DESIGN.md", matrix="../../qa/int/MATRIX.md")
        code1, codes1 = self.gate(self._tree_with_results(**{"plans/p/ORCHESTRATION.md": orch_no_backlogs}))
        self.assertEqual(code1, 1)
        self.assertIn("E-LINK-MISSING", codes1)

        b_no_matrix = fm("backlog", design="../../specs/s/DESIGN.md") + "### T-B-01 B\n"
        code2, codes2 = self.gate(self._tree_with_results(**{"plans/p/b-backlog.md": b_no_matrix}))
        self.assertEqual(code2, 1)
        self.assertIn("E-NO-MATRIX", codes2)

    def test_gate_pr_wrong_artifact_type(self):
        code, codes = self.gate(feature_tree(), target="plans/p/PLAN.md")
        self.assertEqual((code, codes), (1, {"E-PARSE"}))


class LinksExtraTypes(Base):
    def test_investigation_review_audit_artifacts_pass(self):
        files = feature_tree(**{
            "debug/2026-12-16-x/INVESTIGATION.md": fm("investigation") + "## Symptom\nCrash\n",
            "debug/2026-12-16-y/INVESTIGATION.md": fm("investigation", plan="../../plans/p/PLAN.md") + "## Symptom\nBug\n",
            "reviews/feat-x/REVIEW.md": fm("review", design="../../specs/s/DESIGN.md") + "## Summary\nOk\n",
            "audits/2026-12-16-all/REPORT.md": fm("audit") + "## Verdict\nHealthy\n",
        })
        write(self.root, files)
        self.assertEqual(self.codes(["links", "--root", str(self.root)]), (0, set()))


if __name__ == "__main__":
    unittest.main()
