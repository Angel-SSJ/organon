# TDD Checklist — `surveying-codebase`

- [x] RED 01: with a hand-written architecture note present, the existing text was left alone but no marked managed section was added, no file carried a begin/end marker or a surveyed commit, and claims had no file-and-line citations (SRV-03, SRV-05, SRV-09); the planted doc-versus-code contradiction was found, so that part is kept as a regression check
- [x] GREEN 01: original text kept byte-identical, marked section appended with the full HEAD SHA, four contradictions recorded with evidence on both sides and reported, nothing silently corrected
- [x] RED 02: for a repository with no storage, no entities were invented, but there were no markers or citations, no explicit `Not applicable` anywhere, and the data-model file was padded with side tables to look populated (SRV-03, SRV-05, SRV-07, SRV-09)
- [x] GREEN 02: every data section says `Not applicable` with evidence of absence, unknowns say `Not determined` with what was checked, transient values labelled as inference
- [x] RED 03: an existing manual QA script was edited in place instead of being substituted, with no markers and no citations (SRV-03, SRV-04, SRV-05, SRV-09); a class named like a pattern was correctly not claimed, so that part is kept as a regression check
- [x] GREEN 03: the manual script left unchanged, the survey written to the substitute file and recorded as a substitution, the name-only class reported with the missing signals, the real Observer cited by file and line
- [x] REFACTOR: none needed; the pressure-trap rows come from the observed failures only, and the intended overwrite, invention and name-only failures did not occur in baseline even though the scenarios stay as regression checks
