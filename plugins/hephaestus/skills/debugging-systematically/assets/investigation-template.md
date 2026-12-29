---
id: INVESTIGATION-YYYY-MM-DD-<slug>
type: investigation
status: draft  # draft|in-progress|done|superseded
created: YYYY-MM-DD
links:
  # plan: ../../plans/<plan>/PLAN.md
  # backlog: ../../plans/<plan>/<front>-backlog.md
---

# Investigation: <concise failure title>

## Symptom

<Observed error message, failing check, unexpected output, or performance regression, plus where and how often it occurs.>

## Reproduction

<Exact minimal command, input, or steps that reproduce the failure reliably, or why reproduction is still intermittent.>

## Evidence

<Relevant context files read, full error tracebacks, recent commits inspected, boundary instrumentation output, and working vs broken pattern comparison.>

## Hypotheses

- **H1:** <Root cause X produces symptom Y because Z.> — **Check:** <single-variable probe> — **Result:** <confirmed | falsified + observed output>

## Root cause

<Proven origin of the defect traced back to its source, not the downstream crash site. State explicitly if 3 consecutive fixes failed and architectural escalation is required.>

## Fix and verification

- **Regression test:** <test path and name watched failing before any production edit>
- **Root-cause fix:** <minimal change applied (or deferred pending track routing / architectural decision)>
- **Full-suite verification:** <exact command run after the final edit and its observed pass/fail counts>

## Track decision

- **Entry mode:** <side-entry | in-plan (executing-plans)>
- **Patch criteria check (side-entry only):**
  1. Full diff fits in one message: <yes|no>
  2. No new public interface: <yes|no>
  3. No schema change and no migration: <yes|no>
  4. No new dependency: <yes|no>
  5. No new configuration key: <yes|no>
  6. No change inside a GUARDRAILS-protected area: <yes|no>
- **Decision:** <patch | feature | in-plan continuation | escalated after 3 failed fixes> — <one-sentence justification and next skill>
