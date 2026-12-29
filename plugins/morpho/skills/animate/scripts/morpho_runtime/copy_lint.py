"""Deterministic offline anti-slop copy linter for Morpho (pure Python stdlib)."""

from __future__ import annotations

import re
from html.parser import HTMLParser
from pathlib import Path
from typing import Any, Sequence

from .contracts import (
    CheckRecord,
    EvidenceRecord,
    Finding,
    OperationResult,
)

SLOP_WORDS: tuple[str, ...] = (
    "delve",
    "tapestry",
    "testament to",
    "realm",
    "embark",
    "beacon",
    "multifaceted",
    "paradigm",
    "myriad",
    "plethora",
    "meticulous",
    "intricate",
    "interplay",
    "garner",
    "boasts",
    "elevate",
    "unlock",
    "unleash",
    "empower",
    "harness",
    "supercharge",
    "turbocharge",
    "seamless",
    "effortless",
    "cutting-edge",
    "revolutionary",
    "transformative",
    "holistic",
    "next-level",
    "next-generation",
    "world-class",
    "best-in-class",
    "game-changer",
    "game-changing",
    "state-of-the-art",
    "bespoke",
    "synergy",
    "leverage",
    "reimagine",
    "unparalleled",
    "unrivalled",
)

STOCK_PHRASES: tuple[str, ...] = (
    "in today's fast-paced world",
    "unlock the power of",
    "the future of",
    "say goodbye to",
    "join thousands of",
    "trusted by teams worldwide",
    "imagine a world where",
    "ready to transform",
    "look no further",
    "one-stop shop",
    "at your fingertips",
    "in just a few clicks",
    "here's the thing",
    "let that sink in",
    "this section shows",
    "below, you'll find",
)

RESIDUE_PATTERNS: tuple[tuple[str, re.Pattern[str]], ...] = (
    ("llm-assistant-preamble", re.compile(r"\b(?:Certainly!|I hope this helps)\b", re.IGNORECASE)),
    ("bracket-placeholder", re.compile(r"\[(?:Company Name|Product Name|NEED|TODO|INSERT[^\]]*)\]", re.IGNORECASE)),
    ("lorem-ipsum", re.compile(r"\blorem\s+ipsum\b", re.IGNORECASE)),
    ("unrendered-template-token", re.compile(r"\{\{[^{}\n]{1,64}\}\}")),
)

DEFAULT_CAST: tuple[str, ...] = (
    "Okafor",
    "Priya Raman",
    "Priya Shah",
    "Priya Nair",
    "Elara",
    "Fieldnote",
    "Kestrel",
    "Halcyon",
    "Brightloop",
    "Acme",
    "Northwind",
    "Lumen",
    "Nimbus",
)

VIRTUE_WORDS: tuple[str, ...] = (
    "honest",
    "calm",
    "quiet",
    "genuinely",
    "truly",
    "simply",
    "thoughtful",
    "carefully",
    "intentional",
    "steady",
    "dependable",
)

CONTRAST_PATTERN = re.compile(
    r"\b(?:rather than|instead of|without the|isn['’]t just|not just\b.{0,40}\bbut\b)",
    re.IGNORECASE,
)

NEGATION_RUN_PATTERN = re.compile(
    r"\bNo\s+[A-Za-z][A-Za-z0-9\s-]{1,24}[.,]\s+No\s+[A-Za-z][A-Za-z0-9\s-]{1,24}",
    re.IGNORECASE,
)


class _VisibleHtmlTextExtractor(HTMLParser):
    """Extract visible text from HTML while skipping script/style/template/svg blocks."""

    _SKIP_TAGS = frozenset({"script", "style", "noscript", "template", "svg"})

    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self._skip_depth = 0
        self._chunks: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        t = tag.lower()
        if t in self._SKIP_TAGS:
            self._skip_depth += 1
        elif self._skip_depth == 0 and t in {"p", "div", "section", "h1", "h2", "h3", "h4", "li", "br", "tr"}:
            self._chunks.append("\n")

    def handle_endtag(self, tag: str) -> None:
        t = tag.lower()
        if t in self._SKIP_TAGS and self._skip_depth > 0:
            self._skip_depth -= 1

    def handle_data(self, data: str) -> None:
        if self._skip_depth == 0:
            self._chunks.append(data)

    def text(self) -> str:
        return "".join(self._chunks)


def _extract_prose(raw: str, suffix: str) -> str:
    ext = suffix.lower()
    if ext in {".html", ".htm"}:
        parser = _VisibleHtmlTextExtractor()
        parser.feed(raw)
        parser.close()
        return parser.text()
    if ext in {".md", ".markdown"}:
        # Strip fenced code blocks and inline code spans so identifiers are not linted as prose.
        without_fences = re.sub(r"```[\s\S]*?```", "\n", raw)
        return re.sub(r"`[^`\n]+`", " ", without_fences)
    return raw


def _excerpt(text: str, start: int, end: int, radius: int = 45) -> str:
    lo = max(0, start - radius)
    hi = min(len(text), end + radius)
    snippet = " ".join(text[lo:hi].split())
    return snippet


def _line_number(text: str, pos: int) -> int:
    return text.count("\n", 0, pos) + 1


def lint_copy_text(
    raw_text: str,
    *,
    artifact_label: str = "<inline>",
    suffix: str = ".txt",
    brand_words: Sequence[str] = (),
) -> OperationResult:
    """Lint prose for 1st/2nd-generation AI copy tells, residue, default cast, and device budgets."""
    prose = _extract_prose(raw_text, suffix)
    allowed_brands = {w.strip().lower() for w in brand_words if w and w.strip()}
    findings: list[Finding] = []
    idx = 0

    def add_finding(
        *,
        rule_id: str,
        severity: str,
        classification: str,
        expected: str,
        observed: str,
        remedy: str,
        location: str,
        detail: str,
    ) -> None:
        nonlocal idx
        idx += 1
        findings.append(
            Finding(
                id=f"COPY-{idx:03d}",
                ruleId=rule_id,
                authority="heuristic",
                artifact=artifact_label,
                layer=None,
                severity=severity,  # type: ignore[arg-type]
                expected=expected,
                observed=observed,
                remedy=remedy,
                reproduction=[f"Run morpho lint-copy on {artifact_label}"],
                verification="failed",
                classification=classification,  # type: ignore[arg-type]
                evidence=[
                    EvidenceRecord(
                        path=artifact_label,
                        location=location,
                        detail=detail,
                    )
                ],
            )
        )

    # 1. Template / LLM residue
    for label, pattern in RESIDUE_PATTERNS:
        for match in pattern.finditer(prose):
            line = _line_number(prose, match.start())
            add_finding(
                rule_id="copy-residue",
                severity="high",
                classification="defect",
                expected="Rendered UI copy contains no LLM preamble, lorem ipsum, or unrendered placeholders.",
                observed=f"Detected {label}: {match.group(0)!r}",
                remedy="Remove template or assistant residue and replace with verified domain copy.",
                location=f"line {line}",
                detail=_excerpt(prose, match.start(), match.end()),
            )

    # 2. 1st-gen slop words
    for word in SLOP_WORDS:
        if word.lower() in allowed_brands:
            continue
        pat = re.compile(rf"\b{re.escape(word)}\b", re.IGNORECASE)
        for match in pat.finditer(prose):
            line = _line_number(prose, match.start())
            add_finding(
                rule_id="copy-slop-word",
                severity="medium",
                classification="defect",
                expected="Copy replaces generic hype words with concrete mechanisms, facts, or user outcomes.",
                observed=f"Slop word detected: {match.group(0)!r}",
                remedy="Replace with a concrete fact, mechanism, or pass --brand-word if it is an exact client brand/trade term.",
                location=f"line {line}",
                detail=_excerpt(prose, match.start(), match.end()),
            )

    # 3. Stock AI phrases & process talk
    for phrase in STOCK_PHRASES:
        pat = re.compile(re.escape(phrase), re.IGNORECASE)
        for match in pat.finditer(prose):
            line = _line_number(prose, match.start())
            add_finding(
                rule_id="copy-stock-phrase",
                severity="medium",
                classification="defect",
                expected="Copy avoids stock marketing clichés and self-referential process narration.",
                observed=f"Stock phrase detected: {match.group(0)!r}",
                remedy="State the user outcome, mechanism, or constraint directly in plain language.",
                location=f"line {line}",
                detail=_excerpt(prose, match.start(), match.end()),
            )

    # 4. Default AI cast names
    for name in DEFAULT_CAST:
        if name.lower() in allowed_brands:
            continue
        pat = re.compile(rf"\b{re.escape(name)}\b")
        for match in pat.finditer(prose):
            line = _line_number(prose, match.start())
            add_finding(
                rule_id="copy-default-cast",
                severity="medium",
                classification="defect",
                expected="Examples avoid overused synthetic AI persona/company names.",
                observed=f"Default synthetic name detected: {match.group(0)!r}",
                remedy="Use client-supplied names or realistic domain-appropriate examples (or pass --brand-word if real).",
                location=f"line {line}",
                detail=_excerpt(prose, match.start(), match.end()),
            )

    # 5. 2nd-gen virtue words budget (allow up to 2 literal uses before flagging)
    virtue_hits: list[tuple[int, str]] = []
    for word in VIRTUE_WORDS:
        if word.lower() in allowed_brands:
            continue
        pat = re.compile(rf"\b{re.escape(word)}\b", re.IGNORECASE)
        for match in pat.finditer(prose):
            virtue_hits.append((_line_number(prose, match.start()), match.group(0)))
    if len(virtue_hits) > 2:
        sample = ", ".join(f"{w} (L{ln})" for ln, w in virtue_hits[:6])
        add_finding(
            rule_id="copy-virtue",
            severity="medium" if len(virtue_hits) > 4 else "low",
            classification="defect" if len(virtue_hits) > 4 else "recommendation",
            expected="Copy shows trustworthiness through facts and limits rather than repeated self-praise virtue words (<= 2).",
            observed=f"Found {len(virtue_hits)} virtue-word occurrences: {sample}",
            remedy="Cut self-describing adjectives (honest, calm, quiet, thoughtful) and replace with concrete facts.",
            location=f"line {virtue_hits[0][0]}",
            detail=sample,
        )

    # 6. Contrast frame device budget (<= 2 combined)
    contrast_hits = list(CONTRAST_PATTERN.finditer(prose))
    if len(contrast_hits) > 2:
        lines = ", ".join(f"L{_line_number(prose, m.start())}" for m in contrast_hits[:6])
        add_finding(
            rule_id="copy-contrast-budget",
            severity="medium" if len(contrast_hits) > 4 else "low",
            classification="defect" if len(contrast_hits) > 4 else "recommendation",
            expected="Contrast frames ('rather than', 'instead of', 'without the', 'not just X but Y') stay within budget (<= 2).",
            observed=f"Found {len(contrast_hits)} contrast frames ({lines}).",
            remedy="State the positive fact directly on most headings and paragraphs.",
            location=f"line {_line_number(prose, contrast_hits[0].start())}",
            detail=_excerpt(prose, contrast_hits[0].start(), contrast_hits[0].end()),
        )

    # 7. Negation run device budget (<= 1)
    negation_hits = list(NEGATION_RUN_PATTERN.finditer(prose))
    if len(negation_hits) > 1:
        lines = ", ".join(f"L{_line_number(prose, m.start())}" for m in negation_hits[:6])
        add_finding(
            rule_id="copy-negation-budget",
            severity="medium" if len(negation_hits) > 3 else "low",
            classification="defect" if len(negation_hits) > 3 else "recommendation",
            expected="Negation runs ('No X. No Y.') stay within budget (<= 1).",
            observed=f"Found {len(negation_hits)} negation runs ({lines}).",
            remedy="Keep at most one verifiable refusal; state what the product does directly elsewhere.",
            location=f"line {_line_number(prose, negation_hits[0].start())}",
            detail=_excerpt(prose, negation_hits[0].start(), negation_hits[0].end()),
        )

    has_defect = any(f["classification"] == "defect" for f in findings)
    check = CheckRecord(
        ruleId="COPY-LINT",
        method="static",
        status="failed" if has_defect else "passed",
        evidence=[
            EvidenceRecord(
                path=artifact_label,
                location="document",
                detail=(
                    f"Analyzed {len(prose.split())} words; "
                    f"findings={len(findings)} "
                    f"(defects={sum(1 for f in findings if f['classification'] == 'defect')})."
                ),
            )
        ],
    )

    return OperationResult(
        status="reported",
        changedPaths=[],
        findings=findings,
        checks=[check],
        affectedConsumers=[],
        unresolved=[],
    )


def lint_copy_file(
    file_path: Path,
    *,
    workdir: Path | None = None,
    brand_words: Sequence[str] = (),
) -> OperationResult:
    """Read-only file wrapper with path containment when workdir is provided."""
    raw_path = Path(file_path)
    if workdir is not None:
        root = Path(workdir).resolve()
        candidate = raw_path if raw_path.is_absolute() else (root / raw_path)
        resolved = candidate.resolve()
        try:
            label = resolved.relative_to(root).as_posix()
        except ValueError as exc:
            return OperationResult(
                status="blocked",
                changedPaths=[],
                findings=[
                    Finding(
                        id="COPY-PATH-001",
                        ruleId="D32",
                        authority="plugin-policy",
                        artifact=None,
                        layer=None,
                        severity="high",
                        expected="Target copy file resides inside the declared workdir.",
                        observed=str(exc),
                        remedy="Supply a file path contained within --workdir.",
                        reproduction=["Run morpho lint-copy with a valid in-workspace --file path."],
                        verification="failed",
                        classification="defect",
                        evidence=[EvidenceRecord(path="cli-input", location="cli:--file", detail=f"{file_path}: {exc}")],
                    )
                ],
                checks=[
                    CheckRecord(
                        ruleId="D32",
                        method="static",
                        status="failed",
                        evidence=[EvidenceRecord(path="cli-input", location="cli:--file", detail=f"{file_path}: {exc}")],
                    )
                ],
                affectedConsumers=[],
                unresolved=["Target file path escapes workdir."],
            )
    else:
        resolved = raw_path.resolve()
        label = resolved.name

    if not resolved.is_file():
        return OperationResult(
            status="blocked",
            changedPaths=[],
            findings=[
                Finding(
                    id="COPY-MISSING-001",
                    ruleId="D32",
                    authority="plugin-policy",
                    artifact=label,
                    layer=None,
                    severity="high",
                    expected="Target copy file exists and is readable.",
                    observed=f"File not found: {label}",
                    remedy="Pass an existing HTML, Markdown, or text file to --file.",
                    reproduction=[f"Run morpho lint-copy --file {label}"],
                    verification="failed",
                    classification="defect",
                    evidence=[EvidenceRecord(path=label, location="filesystem", detail="Missing target file.")],
                )
            ],
            checks=[
                CheckRecord(
                    ruleId="COPY-LINT",
                    method="static",
                    status="failed",
                    evidence=[EvidenceRecord(path=label, location="filesystem", detail="Missing target file.")],
                )
            ],
            affectedConsumers=[],
            unresolved=[f"Missing file: {label}"],
        )

    raw = resolved.read_text(encoding="utf-8")
    return lint_copy_text(raw, artifact_label=label, suffix=resolved.suffix, brand_words=brand_words)
