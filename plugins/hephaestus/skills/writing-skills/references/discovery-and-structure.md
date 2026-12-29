# Discovery, Structure, and Packaging

Reference for `writing-skills` (`SKL-02`, `SKL-05`). Load when authoring or tightening a skill's frontmatter, directory layout, examples, or cross-references.

## 1. When a Skill Earns Its Place

Create a skill when:
- A technique, discipline, or workflow is non-obvious and recurs across projects.
- Judgment calls are required that cannot be enforced purely by a linter or regex.

Do not create a skill for:
- One-off session narratives ("how we fixed bug X on date Y").
- Project-specific rules (place those in repository instructions or `GUARDRAILS.md`).
- Purely mechanical checks that belong in a deterministic script or validator.

## 2. Frontmatter and Discovery Optimization

Agents scan skill frontmatter to decide whether to load the full skill body.

- **Required fields:** `name` and `description` (YAML frontmatter `<= 1024` characters total).
- **`name`:** lowercase letters, numbers, and hyphens only, matching the parent directory name. Prefer active gerunds (`writing-skills`, `debugging-systematically`, `driving-tests-first`) over passive nouns (`skill-creation`, `debug-helpers`).
- **`description`:**
  - Must start with `Use when`.
  - Written in third person.
  - States triggering conditions, symptoms, and contexts **only** (`<= 500` characters preferred).
  - **Never summarizes the skill's workflow or output.** Summarizing steps causes agents to act on the description and skip reading `SKILL.md`.
  - Include searchable error messages, symptoms, and synonyms (`flaky`, `timeout`, `drift`, `worktree`, `migration`). Keep triggers stack-agnostic unless the skill is explicitly stack-specific.

Illustrative example:
```yaml
# Avoid: summarizes workflow and omits "Use when" at the start
description: Summarizes PR diffs in 3 bullets focusing on intent instead of file lists. Use when writing PRs.

# Target: trigger conditions and symptoms only
description: Use when drafting pull request summaries, condensing large diffs, or fixing overly verbose change descriptions.
```

## 3. Directory Layout and Progressive Disclosure

Use a flat namespace under `skills/`:

```
skills/
  <skill-name>/
    SKILL.md          # Core rules, recipe, traps, red flags (<= 500 words default)
    references/       # Deep checklists, rubrics, provider guides (100+ lines)
    assets/           # Templates filled by the skill
    scripts/          # Deterministic helpers invoked via interpreter
```

- Keep `SKILL.md` concise so always-loaded or frequently-loaded instructions preserve context budget. Move detailed rubrics, CLI flag catalogs, and long checklists into `references/`.
- **Script invocation:** always invoke bundled scripts through their interpreter (`python scripts/tool.py`, `bash scripts/tool.sh`, `node scripts/tool.js`), never by bare path (`./scripts/tool.sh`). Some plugin packagers strip executable permissions, causing bare-path invocations to fail.
- **Cross-references:** reference other skills by canonical skill name with an explicit marker (`REQUIRED SUB-SKILL: <name>` or `REQUIRED BACKGROUND: <name>`). Never use `@path/to/SKILL.md` syntax, which force-loads unrelated files into context prematurely.

## 4. Examples and Diagrams

- **One strong example beats many weak ones:** provide at most one complete, runnable or concrete example in the most fitting language/format. Avoid multi-language dilution (`example.js`, `example.py`, `example.go`) and session storytelling.
- **Flowcharts:** include a small diagram only when a branching decision is genuinely non-obvious. Never use flowcharts for linear step lists or to embed code snippets.
