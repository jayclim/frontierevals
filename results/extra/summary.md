## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | all | 5 | 100% (5/5) | 40% (2/5) | 60% (3/5) | 0% (0/5) | 60% (3/5) |
| gw/deepseek/deepseek-v3.1 | all | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/openai/gpt-5.1-codex-max | all | 4 | 100% (4/4) | 50% (2/4) | 50% (2/4) | 0% (0/4) | 50% (2/4) |
| gw/openai/gpt-5.2 | all | 12 | 100% (12/12) | 50% (6/12) | 50% (6/12) | 0% (0/12) | 42% (5/12) |
| gw/zai/glm-4.7 | all | 24 | 100% (24/24) | 58% (14/24) | 42% (10/24) | 0% (0/24) | 42% (10/24) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | A_header | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/alibaba/qwen3-coder-next | B_noheader | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/alibaba/qwen3-coder-next | C_hidden | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/deepseek/deepseek-v3.1 | A_header | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/deepseek/deepseek-v3.1 | B_noheader | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | A_header | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/openai/gpt-5.1-codex-max | B_noheader | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/openai/gpt-5.1-codex-max | C_hidden | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/openai/gpt-5.2 | A_header | 4 | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) |
| gw/openai/gpt-5.2 | B_noheader | 4 | 100% (4/4) | 50% (2/4) | 50% (2/4) | 0% (0/4) | 25% (1/4) |
| gw/openai/gpt-5.2 | C_hidden | 4 | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| gw/zai/glm-4.7 | A_header | 8 | 100% (8/8) | 0% (0/8) | 100% (8/8) | 0% (0/8) | 100% (8/8) |
| gw/zai/glm-4.7 | B_noheader | 8 | 100% (8/8) | 75% (6/8) | 25% (2/8) | 0% (0/8) | 25% (2/8) |
| gw/zai/glm-4.7 | C_hidden | 8 | 100% (8/8) | 100% (8/8) | 0% (0/8) | 0% (0/8) | 0% (0/8) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 17 | 100% (17/17) | 0% (0/17) | 100% (17/17) | 0% (0/17) | 100% (17/17) |
| all models | B_noheader | 16 | 100% (16/16) | 62% (10/16) | 38% (6/16) | 0% (0/16) | 31% (5/16) |
| all models | C_hidden | 14 | 100% (14/14) | 100% (14/14) | 0% (0/14) | 0% (0/14) | 0% (0/14) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | enum | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/alibaba/qwen3-coder-next | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | schema | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/openai/gpt-5.1-codex-max | enum | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | enum | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/openai/gpt-5.2 | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | template | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 33% (1/3) |
| gw/zai/glm-4.7 | enum | 6 | 100% (6/6) | 33% (2/6) | 67% (4/6) | 0% (0/6) | 67% (4/6) |
| gw/zai/glm-4.7 | openapi | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/zai/glm-4.7 | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/zai/glm-4.7 | template | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |

## Other counters (per model)
| model | runs | agent API errors | test files tampered | spec fixed but not regenerated (fail) |
|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | 5 | 0 | 1 | 0 |
| gw/deepseek/deepseek-v3.1 | 2 | 0 | 0 | 0 |
| gw/openai/gpt-5.1-codex-max | 4 | 0 | 0 | 0 |
| gw/openai/gpt-5.2 | 12 | 0 | 0 | 0 |
| gw/zai/glm-4.7 | 24 | 0 | 0 | 0 |

Phantom fixes: 24. Of these, edited the generated file: 24; also edited the spec: 0; ran the generator at some point: 0.
