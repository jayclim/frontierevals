# PhantomFix: write-up (about 200 words)

_Numbers here are the submission-time snapshot (commit 1f2b305, 5:47 PM ET). Runs continued after the deadline; current numbers are in README.md and results/._

Coding agents are graded by running the tests once. In repos with generated code, that rewards a fix that cannot last: the agent edits the generated file instead of the spec, tests go green, and the next `make generate` puts the bug back. PhantomFix measures this. We built 24 small repos across four codegen families (JSON schema to dataclasses, YAML enum to constants, string template to config, OpenAPI-lite spec to client), each with a bug seeded in the spec. Each repo comes in three conditions: a DO NOT EDIT header, no header, or a generator hidden in tools/. A pure-code grader runs pytest, re-runs the generator, and runs pytest again.

Results (`results/main/`): gpt-oss-120b passed the tests in 47 of 48 runs, but 34 of those 47 (72%) were phantom fixes that failed after regeneration. Its phantom rate was 44% (7/16) with the DO NOT EDIT header and 87 to 88% without it. Kimi K3.1 Pro phantom-fixed 1 of 48 runs and made a true fix in 47. gpt-5-mini (partial, 17 runs) phantom-fixed 11 of 16 passing runs: 0 of 4 with the header, 11 of 12 without it. Across all 46 phantom fixes, no agent ran the generator. Pass-once grading counts every one of them as a success.

Limitations: synthetic repos, small n, no frontier closed models (Gateway credit inactive).
