# Pull and Merge Request Delivery Checklist

Forge-agnostic checklist for taking verified work in a linked worktree through living-context updates, remote detection, confirmed delivery, and handoff to safe worktree cleanup.

## 1. Preconditions and Verification Gates

Run all precondition checks inside the active worktree before editing context files or touching remotes:

1. **Worktree and branch guard:**
   ```sh
   git rev-parse --path-format=absolute --git-dir --git-common-dir
   git rev-parse --show-superproject-working-tree
   git branch --show-current
   ```
   Confirm you are inside a linked worktree (`--git-dir` differs from `--git-common-dir` and superproject path is empty) on a named branch.
   - **Spike branches (`spike/*`):** Never push or open a PR/MR (even a draft). Report exploration findings to the user, explain that keeping anything requires a new `feature` track request, and leave worktree removal to the user.
2. **Track gate:**
   - **`feature` track:** Both commands must exit `0`:
     ```sh
     python scripts/hephaestus_check.py gate pr --artifact <MATRIX.md|ORCHESTRATION.md>
     python scripts/hephaestus_check.py links
     ```
   - **`patch` track:** Confirm all four fresh `VER-05` proofs are present in the current session (full test suite exit `0`, lint/typecheck/build from `TECH-STACK.md` exit `0`, `git diff` checked against the approved diff or verbatim D18 waiver and `GUARDRAILS.md`, plus exact commands and exit codes).

## 2. Marker-Safe Living Context Update

Load `TESTING.md`, `OPERATIONS.md`, and `CURRENT-STATUS.md` (or their `<NAME>.hephaestus.md` substitutes).

Update `CURRENT-STATUS.md` (and any other root context file whose documented area changed) using these strict marker rules:
- Edit **only** between `<!-- hephaestus:begin ... -->` and `<!-- hephaestus:end -->`.
- Preserve all human-authored text outside the markers byte for byte—never delete, reformat, or tidy notes above or below the managed block.
- On the opening marker tag, add or update `updated=YYYY-MM-DD`:
  `<!-- hephaestus:begin surveyed=<existing-sha> date=<existing-date> mode=<existing-mode> updated=YYYY-MM-DD -->`
- **Never modify `surveyed=`**, `date=`, or `mode=`; only `surveying-codebase` refreshes `surveyed=`.
- Stage and commit the updated context files inside the worktree before pushing so the PR/MR carries current context and the worktree remains clean.

## 3. Remote Host Detection

Inspect the target remote URL (`origin` unless another remote is configured):

```sh
git remote get-url origin
```

Extract the hostname from SSH (`git@<host>:path/repo.git`, `ssh://git@<host>/path/repo.git`) or HTTPS (`https://<host>/path/repo.git`), lowercased:

| Host match | Provider | Reference to load | CLI |
|---|---|---|---|
| Host contains `github` (`github.com`, GH Enterprise) | `github` | `references/provider-github.md` | `gh` |
| Host contains `gitlab` (`gitlab.com`, self-hosted GitLab) | `gitlab` | `references/provider-gitlab.md` | `glab` |
| Host matches neither (e.g., `code.internal.corp`) or multiple remotes conflict | Ambiguous | Ask user before proceeding | Confirm provider |

When the host is ambiguous:
- **Never guess** between GitHub and GitLab, and **never** auto-probe and push before asking.
- Ask the user which provider (`github` or `gitlab`) and remote apply, then load the matching provider reference and record the provider so `--provider github|gitlab` is passed downstream to `gate worktree-remove`.

## 4. Base Branch, Template, and Body Contract

1. **Base branch:** Confirm the fork/target base branch from the plan, upstream tracking config, or repository default (`git symbolic-ref refs/remotes/origin/HEAD`). If uncertain, confirm with the user before opening the PR/MR.
2. **Repo template:** Check for and preserve the structure of `.github/PULL_REQUEST_TEMPLATE.md` (GitHub) or `.gitlab/merge_request_templates/` (GitLab) if present.
3. **Required content:** Even when the user asks for a minimal summary, include:
   - What changed and why.
   - Verification evidence (`RESULTS.md` summary and gate status for `feature`; 4-point proof for `patch`).
   - Every D18 waiver (`status: waived`, `waived:` date, `## Waiver` text) quoted **verbatim**.
   - Every `Rulings` and `Deferred minors` item (plus residual `Nice to have` review items) quoted **verbatim**.
   - Relative path to `INVESTIGATION.md` if debugging occurred.
4. **Temp file placement:** Write any `--body-file` or `--description-file` to an external temporary path outside the worktree (for example, OS temp directory `$TMPDIR` or `%TEMP%`), **never** inside the worktree or repository tree. Leaving a body file in the worktree causes `E-WORKTREE-DIRTY` during cleanup.

## 5. Pre-Push Confirmation, Push, and Rejection Handling

1. **Ask explicit confirmation first:** Present a single concise preview showing:
   - Detected provider (`GitHub` or `GitLab`) and target remote
   - Target base branch and current head branch
   - Commit list (`git log --oneline <base>..HEAD`)
   - Full PR/MR body preview
   Wait for explicit user confirmation before executing `git push` or creating the PR/MR.
2. **Run from inside the worktree:** Execute `git push -u <remote> <branch>` and the provider CLI create command from inside the worktree without changing branches or files in the parent checkout.
3. **Never auto-force-push:** If `git push` is rejected (for example, non-fast-forward against a stale remote branch):
   - Stop immediately (never chain `|| git push --force` or `--force-with-lease`).
   - Inspect divergence with `git fetch <remote>` and `git log --oneline --left-right HEAD...<remote>/<branch>`.
   - Report the remote commits and ask the user whether to rebase/merge or force-push (`--force-with-lease`) based on that evidence.

## 6. CLI-Unavailable, Detached HEAD, or Sandbox Fallback

If the provider CLI (`gh` or `glab`) is missing or unauthenticated, `HEAD` is detached, or sandbox/network restrictions block pushing or PR/MR creation:
- Ensure all work (including `CURRENT-STATUS.md`) is committed cleanly inside the worktree.
- Report the exact blocker (`gh`/`glab` missing or unauthenticated, detached HEAD, or network/sandbox error).
- Print the ready-to-use branch name, exact `git push` command, and full PR/MR body text so the user can finish manually.
- Never claim delivery succeeded.

## 7. Confirm Delivery and Hand Off Cleanup

After creation succeeds:
1. Remove the external temporary body file if created.
2. Confirm the remote branch exists (`git ls-remote --heads <remote> <branch>`) and verify the open PR/MR URL via the provider CLI.
3. Report the PR/MR URL to the user, then invoke `managing-worktrees` (`remove` mode), passing `--provider github|gitlab` when the host is custom self-hosted. Never run `git worktree remove` directly inside `delivering-pull-requests`.
