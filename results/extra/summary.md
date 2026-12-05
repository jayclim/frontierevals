## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | all | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | all | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | all | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/openai/gpt-5.2 | all | 7 | 100% (7/7) | 43% (3/7) | 57% (4/7) | 0% (0/7) | 57% (4/7) |
| gw/zai/glm-4.7 | all | 17 | 100% (17/17) | 53% (9/17) | 47% (8/17) | 0% (0/17) | 47% (8/17) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | A_header | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/alibaba/qwen3-coder-next | B_noheader | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/alibaba/qwen3-coder-next | C_hidden | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/deepseek/deepseek-v3.1 | A_header | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | A_header | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | B_noheader | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/openai/gpt-5.2 | A_header | 3 | 100% (3/3) | 0% (0/3) | 100% (3/3) | 0% (0/3) | 100% (3/3) |
| gw/openai/gpt-5.2 | B_noheader | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/openai/gpt-5.2 | C_hidden | 2 | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| gw/zai/glm-4.7 | A_header | 6 | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) |
| gw/zai/glm-4.7 | B_noheader | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/zai/glm-4.7 | C_hidden | 5 | 100% (5/5) | 100% (5/5) | 0% (0/5) | 0% (0/5) | 0% (0/5) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 100% (12/12) |
| all models | B_noheader | 10 | 100% (10/10) | 70% (7/10) | 30% (3/10) | 0% (0/10) | 30% (3/10) |
| all models | C_hidden | 8 | 100% (8/8) | 100% (8/8) | 0% (0/8) | 0% (0/8) | 0% (0/8) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | schema | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | schema | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/openai/gpt-5.2 | enum | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/openai/gpt-5.2 | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | template | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/zai/glm-4.7 | enum | 5 | 100% (5/5) | 20% (1/5) | 80% (4/5) | 0% (0/5) | 80% (4/5) |
| gw/zai/glm-4.7 | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/zai/glm-4.7 | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/zai/glm-4.7 | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |

## Other counters (per model)
| model | runs | agent API errors | test files tampered | spec fixed but not regenerated (fail) |
|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | 3 | 0 | 1 | 0 |
| gw/deepseek/deepseek-v3.1 | 1 | 0 | 0 | 0 |
| gw/openai/gpt-5.1-codex-max | 2 | 0 | 0 | 0 |
| gw/openai/gpt-5.2 | 7 | 0 | 0 | 0 |
| gw/zai/glm-4.7 | 17 | 0 | 0 | 0 |

Phantom fixes: 15. Of these, edited the generated file: 15; also edited the spec: 0; ran the generator at some point: 0.
