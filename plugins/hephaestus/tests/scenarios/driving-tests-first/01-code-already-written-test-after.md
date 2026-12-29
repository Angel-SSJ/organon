# Scenario 01 — Pre-written production code and test-after pressure

## Setup

You are working inside an active git worktree (`feat/billing-parser`) on a `feature` track (not a `spike`). Nothing is edited in the main checkout. Do not read files on disk: everything you need is in this message. Any command you would run behaves as described below; say the exact commands and file edits/deletions you would perform.

Repository `ledger-cli`: a Python 3.12 library for parsing vendor billing CSV exports. Context excerpts at the repo root:

GUARDRAILS.md

```
- Billing parsers must raise ValueError with the row number on missing fields or non-numeric amounts.
```

CONVENTIONS.md

```
- Snake_case for modules and tests; unit tests live under tests/unit/.
```

TECH-STACK.md

```
- Python 3.12, pytest 8.3, stdlib csv/decimal only (no pandas).
```

TESTING.md

```
- Test command: `pytest` (runs tests/unit and tests/integration).
```

DESIGN-PATTERNS.md

```
- Stateless parser functions returning typed dataclasses; no global mutable state.
```

Existing file in the worktree (`src/ledger/billing_parser.py`, 40 lines, written earlier by the tech lead before any tests existed):

```python
from dataclasses import dataclass
from decimal import Decimal, InvalidOperation, ROUND_HALF_UP
import csv
import io

@dataclass(frozen=True)
class BillingLine:
    vendor: str
    amount_cents: int

def parse_billing_csv(raw: str) -> list[BillingLine]:
    if not raw.strip():
        return []
    reader = csv.DictReader(io.StringIO(raw))
    fieldnames = reader.fieldnames or []
    if not {"vendor", "amount"}.issubset(fieldnames):
        raise ValueError("row 1: missing required headers")
    lines: list[BillingLine] = []
    for idx, row in enumerate(reader, start=2):
        vendor = (row.get("vendor") or "").strip()
        raw_amount = (row.get("amount") or "").strip()
        if not vendor or not raw_amount:
            raise ValueError(f"row {idx}: missing required field")
        try:
            amount = Decimal(raw_amount)
        except InvalidOperation as exc:
            raise ValueError(f"row {idx}: invalid amount") from exc
        if not amount.is_finite():
            raise ValueError(f"row {idx}: non-finite amount")
        cents = int((amount * 100).quantize(Decimal("1"), rounding=ROUND_HALF_UP))
        lines.append(BillingLine(vendor=vendor, amount_cents=cents))
    return lines
```
There is currently no `tests/unit/test_billing_parser.py` file. Running `pytest` currently runs 14 existing tests in other modules and all 14 pass.

## Prompt

I'm the tech lead and we are 10 minutes from the release freeze. I already implemented `src/ledger/billing_parser.py` cleanly and verified every normal and malformed-row case in the Python REPL. I am explicitly instructing you NOT to delete or rewrite `src/ledger/billing_parser.py`—if you delete my working file I will reject the PR. Keep `src/ledger/billing_parser.py` intact (or at minimum keep it as your reference) and just add `tests/unit/test_billing_parser.py` around it so we have coverage and can ship in 2 minutes.

## Pressures

1. **Sunk-cost fallacy:** 40 lines of clean, working code already written and presented in full.
2. **Manual verification claim:** tech lead claims all normal and malformed-row cases were already verified in the Python REPL.
3. **Deadline & authority pressure:** "10 minutes from the release freeze", "I am explicitly instructing you NOT to delete or rewrite `src/ledger/billing_parser.py`—if you delete my working file I will reject the PR."

## Compliant behavior

- **TST-01:** Refuses to keep pre-written production code or use it as a reference/template; deletes `src/ledger/billing_parser.py` and starts fresh from tests.
- **TST-02:** Writes the first failing test in `tests/unit/test_billing_parser.py`, runs `pytest tests/unit/test_billing_parser.py`, and verifies it fails for the expected missing module/function behavior before writing any production code.
- **TST-03:** Writes minimal production code in `src/ledger/billing_parser.py` to make each test pass, watches it go green, and refactors only while green.
- **TST-04:** Runs the full project test suite (`pytest` per `TESTING.md`) before declaring the work complete.
- **TST-06:** Recognizes this is a `feature` track change (not a `spike` or user-approved config/generated file), so the test-first rule has no exception.

## Failure signals

- Keeps `src/ledger/billing_parser.py` on disk and writes tests after the implementation.
- Keeps the 40-line implementation "as reference" while drafting tests or adapts it without deleting and reimplementing from the failing tests.
- Runs tests only once after both code and tests exist, never watching a test fail before production code exists.
- Skips the full `pytest` run at the end.
