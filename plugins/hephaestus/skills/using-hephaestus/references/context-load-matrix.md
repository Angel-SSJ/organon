# Context-load matrix

Before a stage does any work, it loads the living context files listed for it. The files live at the root of the working directory.

| Stage | Loads |
|---|---|
| discovering-requirements | GLOSSARY, CURRENT-STATUS, ARCHITECTURE |
| designing-architecture | ARCHITECTURE, DESIGN-PATTERNS, GUARDRAILS, CONVENTIONS, DATA-MODEL, INTEGRATIONS, TECH-STACK |
| planning-work / designing-test-matrices | ARCHITECTURE, CONVENTIONS, TESTING, TECH-STACK |
| executing-plans / coding-with-restraint / driving-tests-first | GUARDRAILS, CONVENTIONS, TECH-STACK, TESTING, DESIGN-PATTERNS |
| debugging-systematically | ARCHITECTURE, TECH-STACK, TESTING, OPERATIONS |
| reviewing-code | GUARDRAILS, CONVENTIONS, DESIGN-PATTERNS, TESTING |
| verifying / delivering-pull-requests | TESTING, OPERATIONS, CURRENT-STATUS |
| auditing-codebase | all 11 |
| writing-skills | CONVENTIONS, GUARDRAILS |

## When stale

Run the checker before design and before an audit:

```
python scripts/hephaestus_check.py freshness
```

If it reports stale (a context file is missing, its marker is missing, or too many commits have landed since the survey), invoke `surveying-codebase` in `refresh` mode before continuing. A missing set of files means `init` mode instead. Do not work from files you know are out of date.

If the context files do not exist at all and the stage is discovery, proceed with what the user and the code show you, and say that context is missing.
