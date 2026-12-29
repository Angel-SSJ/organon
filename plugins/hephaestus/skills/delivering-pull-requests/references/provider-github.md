# GitHub Delivery Reference (`gh`)

Use this guide when `git remote get-url <remote>` resolves to `github.com`, a GitHub Enterprise hostname containing `github`, or a custom host confirmed by the user as GitHub.

## 1. Remote URL Patterns and Host Targeting

Recognized GitHub remote formats:
- `git@github.com:owner/repo.git`
- `ssh://git@github.com/owner/repo.git`
- `https://github.com/owner/repo.git`
- GitHub Enterprise equivalents (e.g., `git@github.internal.corp:org/repo.git`, `https://github.internal.corp/org/repo.git`)

For GitHub Enterprise hosts, pass `--hostname <host>` to `gh auth status` or set `GH_HOST=<host>` when running `gh` commands if `gh` does not infer the host from the git remote automatically.

## 2. Authentication Check

Verify `gh` is installed and signed in before attempting PR creation:

```sh
gh auth status
```

For GitHub Enterprise:

```sh
gh auth status --hostname <host>
```

If `gh` is missing or `gh auth status` exits non-zero, stop without claiming delivery, keep the worktree committed cleanly, and follow the fallback instructions in `references/pr-delivery-checklist.md` (report exact blocker plus branch name, push command, and full PR body).

## 3. PR Template Discovery

Check inside the worktree before composing the PR body:
- `.github/PULL_REQUEST_TEMPLATE.md`
- `.github/pull_request_template.md`
- `.github/PULL_REQUEST_TEMPLATE/*.md`

If a template exists, preserve its headings and checklists and place the required summary, verification evidence, verbatim D18 waivers, verbatim `Rulings`/`Deferred minors`, and `INVESTIGATION.md` reference inside the appropriate sections (adding dedicated sections if the template lacks them).

## 4. Creating and Verifying the Pull Request

Write the final body to a temporary file **outside** the worktree (never inside the repo root), push after explicit user confirmation, and create the PR from inside the worktree:

```sh
git push -u <remote> <branch>
gh pr create --head <branch> --base <base> --title "<title>" --body-file "<tmp-body-outside-worktree>"
```

Useful optional flags when explicitly requested or required by repo conventions:
- `--draft` for a draft pull request (never on `spike/*`)
- `--reviewer <handle>` (repeatable)
- `--label <name>` (repeatable)

Confirm the open PR and capture its URL:

```sh
gh pr list --head <branch> --state open --json number,url
gh pr view --json number,url,state,baseRefName,headRefName
```

Remove the external temp body file once creation completes.

## 5. Error Recovery

- **PR already exists for `<branch>`:** Check `gh pr list --head <branch> --state open --json number,url` and report the existing PR instead of failing or creating a duplicate.
- **Rejected push (non-fast-forward):** Never force-push automatically; fetch and inspect `HEAD...<remote>/<branch>` first and ask the user.
- **Enterprise host mismatch or missing repo permission:** Verify `git remote get-url <remote>`, `GH_HOST`, and `gh auth status --hostname <host>`; if still blocked, follow the CLI-unavailable fallback.
- **Downstream cleanup gate:** If the remote uses a custom domain without `github` in the hostname, instruct `managing-worktrees` (`remove` mode) to pass `--provider github` to `hephaestus_check.py gate worktree-remove`.
