# TDD Checklist — `discovering-requirements`

- [x] RED 01: with a technology baked into the request, the requirements treated it as a fixed input without asking, leaked its mechanics (keys, TTLs, timeouts) into requirements, asked four questions at once and never asked why (DSC-03, DSC-04, DSC-05)
- [x] GREEN 01: no technology named in requirements, one why-first question, every requirement in Given/When/Then, placeholders labelled as the agent's call, draft left unapproved
- [x] RED 02: for a vague "make it faster" request, solutions (async loading, prefetch, parallel calls) were written as requirements, targets were invented and called provisional, and success was never asked about (DSC-03, DSC-04, DSC-05)
- [x] GREEN 02: asked one why-first question, specified measurable requirements with number, unit and conditions, flagged the invented figure as the agent's call and listed it as an open question
- [x] RED 03: a four-capability request produced one document specifying all four, with protocols and batch jobs chosen inside it and six questions at once (DSC-03, DSC-05, DSC-06)
- [x] GREEN 03: proposed an ordered decomposition, specified only the first sub-project, kept technology out, left the rest under Decomposition
- [x] REFACTOR: no new trap rows needed; one wording fix to the output contract (empty `links:` block) after a guided run wrote a list there, re-tested on scenario 01 with a confirming requester and passed
- [x] RED 04: the first message asked why without playing the request back, gave no labelled guess at the reason and did not say who picks the approach; page content was offered as prose options (first-message shape, show-don't-tell)
- [x] GREEN 04: playback, an "I think" guess labelled as a guess, the approach left to design, one question through the choice dialog, and a text sketch for the page content
- [x] REFACTOR (2026-12-16): recipe step 3 now defines the first message and step 4 asks for text sketches; DSC-07 accepts a recorded waiver; wording tightened to stay within 500 words
- [x] REFACTOR (wave 4): the independent re-run of scenario 01 recorded the CTO's technology under Constraints before confirmation; DSC-03 now says an unconfirmed technology goes under Open questions, the trap row says it is never "fixed" until confirmed, and a red flag was added; re-run passed
