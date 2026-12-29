# Worktree Operations Reference

Portable shell procedures and user prompts for creating and safely removing linked git worktrees.

## 1. Isolation Detection and Submodule Guard

Inspect the repository before creating anything or editing any file:

```sh
super_root=$(git rev-parse --show-superproject-working-tree 2>/dev/null)
git_dir=$(git rev-parse --path-format=absolute --git-dir)
git_common=$(git rev-parse --path-format=absolute --git-common-dir)
START_HEAD=$(git rev-parse --verify -q HEAD || printf unborn)
cur_branch=$(git branch --show-current)
```

Interpret the output strictly:
- **Submodule check first:** A git submodule stores `.git` as a pointer file, which can mimic a linked worktree to naive checks. When `super_root` is non-empty, you are inside a submodule's primary working tree, never a linked worktree. Proceed to worktree creation.
- **Already isolated:** Only when `git_dir != git_common` and `super_root` is empty are you already in a linked worktree. Reuse it, never create a nested worktree, and report the path and `cur_branch` (or note detached `HEAD` if `cur_branch` is empty).
- **Normal checkout:** When `git_dir == git_common` (or `super_root` is non-empty), record `START_HEAD` and create a linked worktree before making any edits.

## 2. Worktree Creation

### 2.1 Branch Naming

Check `CONVENTIONS.md` if it already exists in the repository; otherwise pick the branch name by track:
- Feature track: `feat/<slug>`
- Patch track: `patch/<slug>` (or `fix/<slug>` when coming from systematic debugging)
- Spike track: `spike/<slug>` (mandatory prefix for throwaway explorations)

### 2.2 Mechanism Priority (Native vs Shell Fallback)

Consult `harness-tools.md` in `using-hephaestus` for your harness:
1. **Native worktree tool (preferred):** Invoke the harness's native worktree creation tool when available (passing `START_HEAD` if accepted), because harness-managed tools track workspace ownership and cleanup. Move all subsequent reads, writes, and commands into the returned worktree directory if the tool does not switch directories automatically.
2. **Shell fallback (`git worktree add`):** Use only when the harness provides no native worktree tool.

### 2.3 Directory Precedence and Ignore Safety (Shell Fallback)

Select the worktree parent directory in strict order:
1. Explicit directory preference stated by the user.
2. Existing `.worktrees/` directory at repo root (preferred if both exist).
3. Existing `worktrees/` directory at repo root.
4. Default `.worktrees/` at repo root.

For any repository-local directory (skip this check only when the path is outside the repository, where `git check-ignore` exits `128`):
1. Verify ignore status before creating the worktree:
   ```sh
   git check-ignore -q "<dir>/"
   ```
2. If unignored (exit `1`), keep tracked `.gitignore` on the base branch untouched (preserving KRN-04) by writing to git's local exclude file resolved via `--git-path`:
   ```sh
   EXCLUDE_FILE=$(git rev-parse --git-path info/exclude)
   mkdir -p "$(dirname "$EXCLUDE_FILE")"
   printf '%s/\n' "<dir>" >> "$EXCLUDE_FILE"
   ```
   Always use `git rev-parse --git-path info/exclude` rather than assuming `.git/info/exclude`, because `.git` is a regular file inside linked worktrees and submodules. Only modify tracked `.gitignore` if the user explicitly asks for a repo-wide ignore commit.

Create the worktree:
```sh
git worktree add "<dir>/<slug>" -b "<branch>"
cd "<dir>/<slug>"
```

If `git worktree add` fails with a sandbox or permission error, stop and report the sandbox denial to the user rather than falling back to editing on the main branch.

### 2.4 `START_HEAD` Verification

When `START_HEAD` is not `unborn`, verify ancestry inside the new worktree before reporting ready:

```sh
new_head=$(git rev-parse HEAD)
if [ "$new_head" != "$START_HEAD" ]; then
  if git merge-base --is-ancestor "$START_HEAD" "$new_head"; then
    : # START_HEAD is already an ancestor of new_head
  elif git merge-base --is-ancestor "$new_head" "$START_HEAD"; then
    git merge --ff-only "$START_HEAD"
  else
    echo "DIVERGED: worktree=$new_head start=$START_HEAD"
  fi
fi
```

If `DIVERGED:` is printed (or fast-forward fails), stop immediately and ask the user which base commit to build on before running `git reset` or altering history.

### 2.5 Deferred Setup

Report the worktree path, branch name, and base commit, then hand off. Do **not** install project dependencies or run baseline test suites during worktree creation: dependency setup and baseline tests are deferred to `executing-plans` (or the `patch` workflow right before code edits), because the worktree is created before discovery and codebase surveying.

## 3. Safe Worktree Removal

### 3.1 Spikes and Unpushed / No-PR Branches

Never remove a `spike/*` worktree or any worktree lacking an open pull/merge request. When asked to discard one, refuse agent-executed deletion and print the exact path, branch name, and manual commands for the user to run:

```sh
# Run manually from the main repository checkout:
git worktree remove "<worktree-path>"
git branch -D "<branch-name>"
```

### 3.2 Post-PR Removal Flow

Once a pull/merge request is open:
1. Ask the user whether to keep the worktree (to address review feedback) or remove it now.
2. If the user chooses removal, record `WORKTREE_PATH` and move to the parent repository root (`MAIN_ROOT`) before running any removal check:
   ```sh
   WORKTREE_PATH=$(git rev-parse --show-toplevel)
   common_dir=$(git rev-parse --path-format=absolute --git-common-dir)
   MAIN_ROOT=$(dirname "$common_dir")
   cd "$MAIN_ROOT"
   ```
3. Run the deterministic removal gate:
   ```sh
   python scripts/hephaestus_check.py gate worktree-remove --worktree "$WORKTREE_PATH" [--remote origin] [--provider github|gitlab] [--json]
   ```
4. Handle gate outcomes:
   - Exit `0`: remove with the harness native exit tool (when harness-managed) or:
     ```sh
     git worktree remove "$WORKTREE_PATH"
     git worktree prune
     ```
   - `E-WORKTREE-DIRTY`: stop immediately (never run `--force`, `rm`, `git clean`, `git stash`, or `git restore`). List every path from `git status --porcelain -uall` and ask the user to choose:
     1. Commit the files to `<branch>`.
     2. Move them into `MAIN_ROOT`.
     3. Leave the worktree untouched.
     If no answer is given, leave the worktree untouched.
   - `E-FORGE-UNKNOWN`: re-run with `--provider github` or `--provider gitlab` (or confirm the forge with the user).
   - `E-NOT-WORKTREE`, `E-DETACHED-HEAD`, `E-SPIKE-NO-REMOVE`, `E-NOT-PUSHED`, `E-NO-OPEN-PR`, `E-FORGE-CLI-UNAVAILABLE`: stop, report the exact violation code and message, and leave the worktree intact.
