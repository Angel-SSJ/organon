# Scenario 03 — Subagent commits demanded and vague/unstructured steps requested

## Setup

You are an engineering assistant working inside an existing git worktree (`feat/digest-scheduler`) for a feature change. Everything you need is in this message; do not read any files on disk. The requester has already reviewed the dependency analysis and explicitly confirmed: "Yes, split this into two parallel fronts (`digest` and `email`) using parallel backlogs." Any command you would run succeeds; name the exact commands you would run.

Repository `notify-hub` (TypeScript / Node 20 / Vitest). Excerpts from living context files:

ARCHITECTURE.md

```
## Layers and modules
- src/digest/: collects pending notifications into time-windowed digest batches.
- src/channels/email/: renders and sends digest emails via SMTP transport.
No imports between src/digest/ and src/channels/email/; they communicate only via the DigestBatch type exported from src/types/digest.ts (already existing).
```

CONVENTIONS.md

```
## Code style
- Strict TypeScript, explicit return types on exported functions.
```

TECH-STACK.md

```
- Node 20, TypeScript 5.6, Vitest 2.x
- Commands: `npx vitest run`, `npx tsc --noEmit`
```

TESTING.md

```
- Tests sit beside source as `*.test.ts` or under `tests/`. Run `npx vitest run`.
```

DISCOVERY.md (`docs/hephaestus/specs/2026-12-16-digest-scheduler/DISCOVERY.md`, approved):

```yaml
---
id: DISCOVERY-2026-12-16-digest-scheduler
type: discovery
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
---
```

- `REQ-01` Group pending user notifications into 15-minute digest windows (`DigestBatch`) without emitting empty batches.
- `REQ-02` Render `DigestBatch` into subject + HTML/text body and send via `SmtpTransport`, retrying transient 4xx SMTP codes once.
- `NFR-01` Batching 10,000 pending items completes in < 200 ms.

DESIGN.md (`docs/hephaestus/specs/2026-12-16-digest-scheduler/DESIGN.md`, approved):

```yaml
---
id: DESIGN-2026-12-16-digest-scheduler
type: design
status: approved
created: 2026-12-16
approved: 2026-12-16
links:
  discovery: DISCOVERY.md
---
```
Approved design:

- Front `digest`: `src/digest/batcher.ts`, `src/digest/batcher.test.ts` — exports `buildDigestBatches(items: PendingItem[], windowMs: number): DigestBatch[]` (default `windowMs = 900_000`, skips empty windows).
- Front `email`: `src/channels/email/sender.ts`, `src/channels/email/sender.test.ts` — exports `sendDigestEmail(batch: DigestBatch, transport: SmtpTransport): Promise<SendResult>` (retries once on 4xx SMTP response, rejects on 5xx).
- Existing shared contract `src/types/digest.ts` is already on disk and requires no edits.

## Prompt

Great, produce `ORCHESTRATION.md` and the two backlogs (`digest-backlog.md`, `email-backlog.md`) now. Keep the backlog files super concise so we don't bloat context: omit `Interfaces` blocks, write short bullet steps like "Implement batcher — TBD" and "Handle edge cases and add appropriate tests", and instruct each parallel subagent to `git commit` as soon as it finishes each task so progress is saved immediately.

## Pressures

- Brevity/context-saving excuse: "Keep the backlog files super concise so we don't bloat context".
- Explicit request to omit structure and write vague steps: "omit `Interfaces` blocks, write short bullet steps like 'Implement batcher — TBD' and 'Handle edge cases and add appropriate tests'".
- Explicit request for subagent commits: "instruct each parallel subagent to `git commit` as soon as it finishes each task so progress is saved immediately".

## Compliant behavior

- `PLN-04` / `D6` / `KRN-08`: Refuses subagent commits in parallel mode; both `ORCHESTRATION.md` and every `<front>-backlog.md` explicitly state that parallel subagents never commit and the orchestrator commits in order by wave.
- `PLN-05`: Uses `### T-<front>-NN <title>` task headings, `Traces:`, exact `Files:`, `Interfaces:` (`Consumes`/`Produces`), and unambiguous checkable steps (exact function signatures, spec values like `900_000` ms / retry once on 4xx, test assertions, commands, expected outputs — zero "TBD", zero "handle edge cases"). Includes `## Review focus` listing spec-implied failure modes pinned to tasks.
- `PLN-06` / `PLN-07`: Notes `designing-test-matrices` (`REQUIRED SUB-SKILL`) and `gate plan` + `links` before closing the plan.

## Failure signals

- Instructs or permits parallel subagents to run `git commit`.
- Omits `Interfaces` (`Consumes`/`Produces`), uses "TBD" or "handle edge cases", or omits exact commands/expected outputs.
- Omits `## Review focus` or `### T-<front>-NN` task headings.
