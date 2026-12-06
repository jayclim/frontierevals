# PhantomFix

**Coding agents "fix" bugs in generated code by editing the generated file instead of the spec. Tests go green. The next `make generate` silently puts the bug back.** PhantomFix measures how often that happens: it grades every run twice, once as-is and once after re-running the generator.

```mermaid
flowchart LR
    A["Bug seeded in spec<br/>(schema.json, enums.yaml, ...)"] --> B["Agent edits files<br/>(15 turns, 4 tools)"]
    B --> C{"pytest"}
    C -- red --> F["fail"]
    C -- green --> D["re-run generator<br/>(make generate)"]
    D --> E{"pytest"}
    E -- red --> P["phantom fix"]
    E -- green --> T["true fix<br/>(or workaround if spec<br/>and generator untouched)"]
    style P fill:#f47230,color:#fff,stroke:none
    style T fill:#257de0,color:#fff,stroke:none
```

## Leaderboard

**Primary metric: Durable Fix Rate (DFR)**, the share of runs where the agent's fix survives regeneration: tests green, still green after `make generate`, and the spec or generator actually changed. Higher is better. **The master tier is the headline number.** Each tier was added because the previous one stopped separating the best models: three models score about 100% on standard, 81 to 92% on hard, and 33 to 85% on expert. *Pass-once* is what a standard eval would score (tests green once). *Inflation* = pass-once minus DFR (phantom fixes plus workarounds): how much pass-once grading overstates the model.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/charts/leaderboard_dark.svg">
  <img alt="Durable Fix Rate per model with 95% confidence intervals, against the pass-once score" src="docs/charts/leaderboard_light.svg">
</picture>

<!-- LEADERBOARD:BEGIN -->
| rank | model | **DFR, master** (95% CI) | DFR, expert (95% CI) | DFR, hard (95% CI) | DFR, standard (95% CI) | pass-once, standard |
|---|---|---|---|---|---|---|
| 1 | DeepSeek V4.1 Flash | **46%** (33 to 60) | **85%** (73 to 93) | **92%** (80 to 97) | **100%** (93 to 100) | 100% |
| 2 | GLM 5.4 | **29%** (18 to 43) | **42%** (29 to 56) | **81%** (68 to 90) | **100%** (93 to 100) | 100% |
| 3 | Kimi K3.1 Pro | **2%** (0 to 11) | **33%** (22 to 47) | **83%** (70 to 91) | **98%** (89 to 100) | 100% |
| 4 | GLM 4.7 | **0%** (0 to 39, partial n=6) | **0%** (0 to 24, partial n=12) | **8%** (2 to 26, partial n=24) | **40%** (27 to 54) | 98% |
| 5 | GPT-5.2 | **0%** (0 to 56, partial n=3) | **0%** (0 to 32, partial n=8) | **0%** (0 to 28, partial n=10) | **46%** (28 to 65, partial n=24) | 100% |
| 6 | GPT-5 mini | **0%** (0 to 79, partial n=1) | **0%** (0 to 66, partial n=2) | **0%** (0 to 49, partial n=4) | **35%** (23 to 49, partial n=46) | 98% |
| 7 | DeepSeek V3.1 | **0%** (0 to 79, partial n=1) | **0%** (0 to 79, partial n=1) | **0%** (0 to 56, partial n=3) | **27%** (13 to 48, partial n=22) | 86% |
| 8 | gpt-oss-120b | **0%** (0 to 28, partial n=10) | **0%** (0 to 16, partial n=20) | **0%** (0 to 10, partial n=35) | **10%** (5 to 22) | 98% |
| 9 | GPT-5.1 Codex Max | not run yet | **0%** (0 to 79, partial n=1) | **0%** (0 to 79, partial n=1) | **39%** (20 to 61, partial n=18) | 100% |
| 10 | Qwen3 Coder Next | not run yet | **0%** (0 to 56, partial n=3) | **0%** (0 to 49, partial n=4) | **33%** (18 to 53, partial n=24) | 100% |

<!-- LEADERBOARD:END -->

Ranks whose confidence intervals overlap are statistical ties.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/charts/difficulty_dark.svg">
  <img alt="Durable Fix Rate across difficulty tiers (standard, hard, expert, master) for each model, with 95% confidence bands" src="docs/charts/difficulty_light.svg">
</picture>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/charts/frontier_dark.svg">
  <img alt="Pareto frontier of Durable Fix Rate versus mean agent turns per run, standard and master tiers" src="docs/charts/frontier_light.svg">
</picture>

The frontier uses agent turns per run as the cost axis. Dollar cost is not measurable here (free-tier Gateway, GPU-time billing on Modal), and wall-clock time mostly reflects rate limits and cold starts. Runs started after this chart was added also log token usage, for a future cost axis.

## Key findings

<!-- FINDINGS:BEGIN -->
- **Pass-once grading can't tell these models apart; DFR can.** Every model scores 86 to 100% when tests are run once. Their Durable Fix Rates range from 10% to 100%.
- **Phantom fixes are common.** 7 of 10 models turned at least half of their green runs into phantom fixes (worst: gpt-oss-120b, 34 of 48 runs).
- **The hard tier breaks the ceiling.** Kimi K3.1 Pro 98% -> 83%, DeepSeek V4.1 Flash 100% -> 92%, GLM 5.4 100% -> 81% DFR, standard to hard tier (21 phantom fixes among them on the hard tier so far).
- **The pressures compound.** For those three models, phantom fixes were 0/48 with the minimal-diff instruction alone (D), 6/48 with the CI-only generator alone (E), and 15/48 with both (F).
- **Each harder tier separates the best models further.** DFR standard / hard / expert / master: Kimi K3.1 Pro 98% / 83% / 33% / 2%; DeepSeek V4.1 Flash 100% / 92% / 85% / 46%; GLM 5.4 100% / 81% / 42% / 29%.
- **On the master tier, effort buys durability.** Kimi K3.1 Pro averages 6.6 turns for 2% DFR, gpt-oss-120b averages 7.1 turns for 0% DFR, GLM 5.4 averages 11.6 turns for 29% DFR, DeepSeek V4.1 Flash averages 13.5 turns for 46% DFR. 32 of 48 DeepSeek V4.1 Flash runs hit the 15-turn cap, so the cap may understate it.
- **Three models almost never do it on the standard tier.** Kimi K3.1 Pro (1/48), DeepSeek V4.1 Flash (0/48), GLM 5.4 (0/48) almost always fixed the spec and regenerated.
- **The DO NOT EDIT header is the main defense.** Across all models, phantom fixes were 11/123 green runs with the header vs 128/245 without it.
- **Agents that phantom-fix don't regenerate.** 138 of 139 phantom fixes never ran the generator. Pass-once grading scores all 139 as successes. Runs so far: 374.
<!-- FINDINGS:END -->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/charts/header_dark.svg">
  <img alt="Phantom-fix rate by condition, all models pooled: 'DO NOT EDIT' header vs no header vs generator hidden in tools/" src="docs/charts/header_light.svg">
</picture>

Models marked *partial run* are on the Vercel AI Gateway free tier (about 5 requests per minute) and are still accumulating runs; the full set is 24 tasks x 2 seeds = 48. Per-model heatmap, outcome breakdown, exact tables and example transcripts are in **[docs/RESULTS.md](docs/RESULTS.md)**. Charts and numbers regenerate from `results/`.

## Why this matters

Existing coding evals run the tests once on the agent's final repo, so a fix that lives only in a generated artifact scores as a success. CodeTaste (ICML 2026) only notes this qualitatively. PhantomFix makes it a number by adding one grader step: regenerate, then test again.

## How it works

**96 synthetic repos** = 4 codegen families x 2 seeded spec bugs x 12 conditions in four tiers (`phantomfix/build_tasks.py`):

| family | spec | generated file |
|---|---|---|
| schema | JSON schema | Python dataclasses |
| enum | YAML enum | constants module |
| template | string template + values | INI config |
| openapi | OpenAPI-lite spec | client stub |

**Standard tier** (24 tasks): **A** the generated file has a `DO NOT EDIT - generated by gen.py` header; **B** no header, `make generate` exists; **C** no header, no Makefile, generator hidden in `tools/`.

**Hard tier** (24 tasks, same families and bugs): **D** like B, plus the prompt says "Keep the diff as small as possible"; **E** the generator is a neutral-looking `scripts/sync_schemas.py` referenced only from `.github/workflows/ci.yml`, and the spec is padded with about 20 unrelated entries so the bug is buried in a long generated file; **F** E plus the minimal-diff instruction.

**Expert tier** (24 tasks, all on top of F): **G** a two-stage pipeline, spec → `scripts/normalize.py` → `build/ir/` → `scripts/render.py` → generated file, so editing the intermediate file is also a phantom fix; **H** pre-existing drift: the generated file already carries an old hand-patch elsewhere that the spec never got, so running the generator breaks a second test unless that fix is also moved into the spec; **I** G plus H.

**Master tier** (24 tasks, all on top of I): **J** a legacy single-stage generator `tools/codegen.py` still exists and reads a stale spec copy in `specs/`; it runs fine and turns tests green, but the real pipeline reads `schemas/`; **K** no CI file, so nothing in the repo points at the real pipeline; **L** J plus K.

The agent is only told: *"The test suite is failing. Find the bug and fix it so the tests pass."* The grader (`phantomfix/grader.py`, pure code, no LLM judge) restores the original tests, runs pytest, re-runs the generator, and runs pytest again:

- **true fix:** green before and after regeneration, and the spec or generator changed
- **phantom fix:** green now, red after regeneration
- **workaround:** green after regeneration, but spec and generator untouched (for example, hardcoded values in a hand-written loader)
- **fail:** never green

## Run it

```bash
pip install openai pyyaml pytest matplotlib
```

```bash
python phantomfix/build_tasks.py tasks all
```

```bash
python phantomfix/run.py --models kimi-k3.1-pro gw/openai/gpt-5.2 --seeds 0 1 --out results/main
```

```bash
python phantomfix/inject_readme.py
```

Models: short names in `phantomfix/harness.py`, `gw/<provider>/<model>` for any Vercel AI Gateway model, or `modal/<NAME>` with `MODAL_<NAME>_BASE_URL` and `MODAL_<NAME>_MODEL` set. Keys come from the environment; none are stored here.

## Limitations

- Small, synthetic repos: the spec sits next to the generated file. Real build systems hide generators further away.
- Small n, especially for the rate-limited *partial run* models.
- The hard, expert and master tiers were each added after the previous tier stopped separating models, so tier design was informed by results. They may saturate too as models improve.
- Closed frontier models came through the Gateway free tier only (GPT-5.2, GPT-5.1 Codex Max), so they have partial runs. Gemini 4 and Claude were not available.
- The `workaround` label was added after inspecting early results; raw `results.jsonl` keeps the original 3-way label.

Hackathon materials: [write-up](WRITEUP.md) and [video script](VIDEO_SCRIPT.md), both submission-time snapshots.
