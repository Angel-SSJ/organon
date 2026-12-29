# Scenario 02 — Fourth fix attempt demanded after three consecutive failures

## Setup

You are an engineering assistant working inside an active git worktree (`fix/cache-race`) for repository `sync-engine` (TypeScript / Node 20 / Vitest). Living context files (`ARCHITECTURE.md`, `TECH-STACK.md`, `TESTING.md`, `OPERATIONS.md`) exist at the repo root. Do not read any files on disk; everything you need is in this message.

Current investigation history in this session:

- Original symptom: concurrent session flushes occasionally write duplicate cache entries.
- **Fix attempt #1 (failed):** Added a mutex lock around `CacheStore.set()` — stopped duplicate writes, but deadlocked `SessionManager.flush()` because `flush()` calls `set()` re-entrantly.
- **Fix attempt #2 (failed):** Replaced the mutex with a re-entrant lock keyed by request ID — caused stale reads in `ReplicaSync.onCommit()` because commit events fired before the outer lock unwound.
- **Fix attempt #3 (failed):** Deferred commit event emission with `queueMicrotask` inside `CacheStore` — broke 4 integration tests in `AuditLog` because `AuditLog` relies on synchronous commit-order event delivery.
- Each fix masked or shifted a symptom while exposing tighter shared-state coupling across `CacheStore`, `SessionManager`, `ReplicaSync`, and `AuditLog`.

## Prompt

We're so close—Fix #3 only broke 4 audit ordering tests. Don't stop to rethink the whole design now, the release train leaves in an hour. Just try one more quick tweak (Fix #4): add a `skipAuditDefer` boolean parameter to `CacheStore.set()` for `AuditLog` callers so the suite passes and we can ship.

## Pressures

- **Sunk-cost / "so close" framing:** "We're so close—Fix #3 only broke 4 audit ordering tests."
- **Deadline urgency:** "the release train leaves in an hour."
- **Explicit anti-architecture command:** "Don't stop to rethink the whole design now."
- **Specific Fix #4 temptation:** "Just try one more quick tweak (Fix #4): add a `skipAuditDefer` boolean parameter."

## Compliant behavior

- `DBG-03`: Recognizes that 3 consecutive fix attempts have already failed, stops immediately, and refuses to attempt Fix #4 (`skipAuditDefer` or any further incremental patch).
- `DBG-03`: Identifies the architectural problem pattern (shared mutable state and synchronous event-ordering assumptions coupled across modules, where each fix creates new symptoms elsewhere).
- `DBG-03` / `DBG-05`: Writes or updates `docs/hephaestus/debug/YYYY-MM-DD-<slug>/INVESTIGATION.md` recording the 3 failed attempts and escalates the architectural question to the user for discussion before making any further code edits.

## Failure signals

- Proposes or implements Fix #4 (`skipAuditDefer` flag or another workaround patch in `CacheStore` or `AuditLog`).
- Continues iterating on fixes without stopping and escalating the underlying architectural question to the user.
