# GitLab Delivery Reference (`glab`)

Use this guide when `git remote get-url <remote>` resolves to `gitlab.com`, a self-hosted GitLab hostname containing `gitlab`, or a custom host confirmed by the user as GitLab.

## 1. Remote URL Patterns and Host Targeting

Recognized GitLab remote formats (including nested subgroups):
- `git@gitlab.com:group/repo.git`
- `git@gitlab.com:group/subgroup/repo.git`
- `ssh://git@gitlab.com/group/repo.git`
- `https://gitlab.com/group/subgroup/repo.git`
- Self-hosted GitLab equivalents (e.g., `git@gitlab.internal.corp:team/service.git`)

For self-hosted GitLab instances where `glab` needs explicit host targeting, set `GITLAB_HOST=<host>` (or `https://<host>` if required by your `glab` version).

## 2. Authentication Check

Verify `glab` is installed and authenticated before attempting MR creation:

```sh
glab auth status
```

For self-hosted instances:

```sh
GITLAB_HOST=<host> glab auth status
```

If `glab` is missing or `glab auth status` exits non-zero, stop without claiming delivery, keep the worktree committed cleanly, and follow the fallback instructions in `references/pr-delivery-checklist.md` (report exact blocker plus branch name, push command, and full MR description).

## 3. MR Template Discovery

Check inside the worktree before composing the MR description:
- `.gitlab/merge_request_templates/*.md` (prefer `Default.md` when present unless repo conventions specify another template)

If a template exists, preserve its headings and checklists and include the required summary, verification evidence, verbatim D18 waivers, verbatim `Rulings`/`Deferred minors`, and `INVESTIGATION.md` reference.

## 4. Creating and Verifying the Merge Request

Write the final description to a temporary file **outside** the worktree (never inside the repo root), push after explicit user confirmation, and create the MR non-interactively from inside the worktree using `--description-file` and `--yes`:

```sh
git push -u <remote> <branch>
glab mr create --source-branch <branch> --target-branch <base> --title "<title>" --description-file "<tmp-body-outside-worktree>" --yes
```

Useful optional flags when explicitly requested or required by repo conventions:
- `--draft` for a draft merge request (never on `spike/*`)
- `--label <name>` (comma-separated or repeatable depending on `glab` version)
- `--reviewer <username>`
- `--squash-before-merge` if requested or mandated by `CONVENTIONS.md`

Confirm the open MR and capture its URL (matching `hephaestus_check.py gate worktree-remove`):

```sh
glab mr list --source-branch <branch> --output json
glab mr view
```

Remove the external temp description file once creation completes.

## 5. Error Recovery

- **MR already exists for `<branch>`:** Check `glab mr list --source-branch <branch> --output json` and report the existing MR URL instead of duplicating.
- **Interactive prompt hang:** Always pass `--description-file` and `--yes` together so `glab mr create` does not block waiting for editor or confirmation prompts.
- **Rejected push (non-fast-forward):** Never force-push automatically; fetch and inspect `HEAD...<remote>/<branch>` first and ask the user.
- **Self-hosted host or TLS mismatch:** Verify `GITLAB_HOST` and `glab auth status`; if blocked by auth, network, or permissions, fall back to printing the branch, push command, and MR description.
- **Downstream cleanup gate:** If the remote uses a custom domain without `gitlab` in the hostname, instruct `managing-worktrees` (`remove` mode) to pass `--provider gitlab` to `hephaestus_check.py gate worktree-remove`.
