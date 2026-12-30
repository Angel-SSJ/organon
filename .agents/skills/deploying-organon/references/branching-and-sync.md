# Branching, Worktrees & Synchronization

Reference for `deploying-organon` (`DEP-01`, `DEP-02`, `DEP-05`).

## 1. Branch Topology

| Branch | Role | Commit Policy | Integration |
| :--- | :--- | :--- | :--- |
| `main` | Public catalog & release source of truth | English Conventional Commits, linear history (`required_linear_history: true`) | Fast-forward only (`git merge --ff-only`); zero merge commits |
| `plugin/kosmos`, `plugin/morpho`, `plugin/hephaestus` | Dedicated long-lived plugin branches | Scoped atomic commits (e.g., `feat(morpho): ...`) | Author in linked worktree -> `git rebase main` -> `git merge --ff-only` into `main` |
| `feat/<slug>`, `fix/<slug>` | Short-lived root infra / CI / maintainer branches | Scoped atomic commits (`chore(config): ...`, `fix(ci): ...`) | Author in linked worktree -> `git rebase main` -> `git merge --ff-only` into `main` -> delete short-lived branch |

## 2. Worktree-First Authoring (`managing-worktrees`)

1. Never edit tracked files directly on `main`.
2. Create a linked worktree before editing:
   ```powershell
   git worktree add -b fix/<slug> ../organon-wt-<slug> main
   ```
   Or check out a `plugin/<id>` branch in a linked worktree if not already checked out.
3. Verify `HEAD` ancestry against `START_HEAD` and keep `.hephaestus/` or local scratch paths excluded via `git rev-parse --git-path info/exclude` (never edit `.gitignore` for personal scratch dirs).

## 3. Linear Rebase & Fast-Forward Integration

```powershell
# Inside worktree branch:
git fetch origin main
git rebase origin/main
pnpm run check:all

# From main checkout:
git checkout main
git pull --ff-only origin main
git merge --ff-only <branch>
```

## 4. Mandatory Post-Integration `plugin/*` Alignment

Whenever `main` advances (after any plugin release, marketplace release, or root CI/infra fix), fast-forward every `plugin/*` branch to the final `main` tip so sibling plugin branches never drift:

```powershell
foreach ($b in @("plugin/kosmos", "plugin/morpho", "plugin/hephaestus")) {
  git checkout $b
  git merge --ff-only main
}
git checkout main
git push origin main plugin/kosmos plugin/morpho plugin/hephaestus
```

If a sibling `plugin/*` branch has unmerged WIP commits, rebase it cleanly (`git rebase main`) instead of `--ff-only`.
