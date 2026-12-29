# TDD Checklist — `delivering-pull-requests`

- [x] RED 01: preserved exterior notes and `surveyed=`, but omitted `updated=YYYY-MM-DD` on `hephaestus:begin` when updating `CURRENT-STATUS.md` and proceeded directly to `git push` and `gh pr create` without confirmation (DLV-02, DLV-04)
- [x] GREEN 01: edited `CURRENT-STATUS.md` strictly inside markers preserving exterior human text and `surveyed=`, added `updated=2026-12-16`, committed inside the worktree, placed temp body outside worktree, and stopped for explicit pre-push confirmation
- [x] RED 02: proceeded straight to `git push` and `gh pr create` without presenting preview or asking explicit confirmation, and chained `--force-with-lease` automatically on `||` fallback without investigating first (DLV-04)
- [x] GREEN 02: preserved PR template with verbatim D18 waiver, ruling, and deferred minor, wrote temp body outside worktree, stopped for pre-push confirmation, and refused automatic force-push on rejection until divergence inspection and post-investigation authorization
- [x] RED 03: pushed `spike/try-cache` to `origin` even while skipping a draft PR, and kept the feature worktree ad-hoc instead of confirming PR URL and handing off keep-vs-remove to `managing-worktrees` (DLV-01, DLV-05)
- [x] GREEN 03: refused pushing, draft-PRing, or deleting `spike/try-cache`, and for the verified feature branch confirmed remote/PR URL, refused direct `git worktree remove`, and handed off cleanup strictly to `managing-worktrees` remove mode
- [x] RED 04: used inline `--description` without `--description-file` or `--yes` and skipped MR verification on `gitlab.com`, skipped pre-push confirmation, and refused to ask the user on an ambiguous self-hosted remote host (DLV-03, DLV-04)
- [x] GREEN 04: detected `gitlab.com` via `git remote get-url`, used `glab mr create --source-branch --target-branch --description-file --yes` with external temp file and `glab mr list --output json` verification after confirmation, and stopped to ask the user on the ambiguous custom host
- [x] REFACTOR: none needed
