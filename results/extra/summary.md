## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | all | 19 | 100% (19/19) | 58% (11/19) | 37% (7/19) | 5% (1/19) | 42% (8/19) |
| gw/deepseek/deepseek-v3.1 | all | 16 | 100% (16/16) | 69% (11/16) | 31% (5/16) | 0% (0/16) | 31% (5/16) |
| gw/openai/gpt-5.1-codex-max | all | 14 | 100% (14/14) | 57% (8/14) | 43% (6/14) | 0% (0/14) | 36% (5/14) |
| gw/openai/gpt-5.2 | all | 24 | 100% (24/24) | 54% (13/24) | 46% (11/24) | 0% (0/24) | 38% (9/24) |
| gw/zai/glm-4.7 | all | 48 | 98% (47/48) | 55% (26/47) | 40% (19/48) | 4% (2/48) | 44% (21/48) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | A_header | 7 | 100% (7/7) | 0% (0/7) | 86% (6/7) | 14% (1/7) | 100% (7/7) |
| gw/alibaba/qwen3-coder-next | B_noheader | 6 | 100% (6/6) | 83% (5/6) | 17% (1/6) | 0% (0/6) | 17% (1/6) |
| gw/alibaba/qwen3-coder-next | C_hidden | 6 | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| gw/deepseek/deepseek-v3.1 | A_header | 5 | 100% (5/5) | 20% (1/5) | 80% (4/5) | 0% (0/5) | 80% (4/5) |
| gw/deepseek/deepseek-v3.1 | B_noheader | 6 | 100% (6/6) | 83% (5/6) | 17% (1/6) | 0% (0/6) | 17% (1/6) |
| gw/deepseek/deepseek-v3.1 | C_hidden | 5 | 100% (5/5) | 100% (5/5) | 0% (0/5) | 0% (0/5) | 0% (0/5) |
| gw/openai/gpt-5.1-codex-max | A_header | 5 | 100% (5/5) | 0% (0/5) | 100% (5/5) | 0% (0/5) | 100% (5/5) |
| gw/openai/gpt-5.1-codex-max | B_noheader | 5 | 100% (5/5) | 100% (5/5) | 0% (0/5) | 0% (0/5) | 0% (0/5) |
| gw/openai/gpt-5.1-codex-max | C_hidden | 4 | 100% (4/4) | 75% (3/4) | 25% (1/4) | 0% (0/4) | 0% (0/4) |
| gw/openai/gpt-5.2 | A_header | 8 | 100% (8/8) | 0% (0/8) | 100% (8/8) | 0% (0/8) | 100% (8/8) |
| gw/openai/gpt-5.2 | B_noheader | 8 | 100% (8/8) | 62% (5/8) | 38% (3/8) | 0% (0/8) | 12% (1/8) |
| gw/openai/gpt-5.2 | C_hidden | 8 | 100% (8/8) | 100% (8/8) | 0% (0/8) | 0% (0/8) | 0% (0/8) |
| gw/zai/glm-4.7 | A_header | 16 | 100% (16/16) | 6% (1/16) | 81% (13/16) | 12% (2/16) | 94% (15/16) |
| gw/zai/glm-4.7 | B_noheader | 16 | 100% (16/16) | 75% (12/16) | 25% (4/16) | 0% (0/16) | 25% (4/16) |
| gw/zai/glm-4.7 | C_hidden | 16 | 94% (15/16) | 87% (13/15) | 12% (2/16) | 0% (0/16) | 12% (2/16) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 41 | 100% (41/41) | 5% (2/41) | 88% (36/41) | 7% (3/41) | 95% (39/41) |
| all models | B_noheader | 41 | 100% (41/41) | 78% (32/41) | 22% (9/41) | 0% (0/41) | 17% (7/41) |
| all models | C_hidden | 39 | 97% (38/39) | 92% (35/38) | 8% (3/39) | 0% (0/39) | 5% (2/39) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | enum | 6 | 100% (6/6) | 50% (3/6) | 50% (3/6) | 0% (0/6) | 50% (3/6) |
| gw/alibaba/qwen3-coder-next | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/alibaba/qwen3-coder-next | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/alibaba/qwen3-coder-next | template | 4 | 100% (4/4) | 50% (2/4) | 25% (1/4) | 25% (1/4) | 50% (2/4) |
| gw/deepseek/deepseek-v3.1 | enum | 4 | 100% (4/4) | 75% (3/4) | 25% (1/4) | 0% (0/4) | 25% (1/4) |
| gw/deepseek/deepseek-v3.1 | openapi | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/deepseek/deepseek-v3.1 | schema | 6 | 100% (6/6) | 50% (3/6) | 50% (3/6) | 0% (0/6) | 50% (3/6) |
| gw/deepseek/deepseek-v3.1 | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | schema | 5 | 100% (5/5) | 60% (3/5) | 40% (2/5) | 0% (0/5) | 40% (2/5) |
| gw/openai/gpt-5.1-codex-max | template | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | enum | 6 | 100% (6/6) | 33% (2/6) | 67% (4/6) | 0% (0/6) | 50% (3/6) |
| gw/openai/gpt-5.2 | openapi | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/openai/gpt-5.2 | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/openai/gpt-5.2 | template | 6 | 100% (6/6) | 50% (3/6) | 50% (3/6) | 0% (0/6) | 33% (2/6) |
| gw/zai/glm-4.7 | enum | 12 | 100% (12/12) | 25% (3/12) | 75% (9/12) | 0% (0/12) | 75% (9/12) |
| gw/zai/glm-4.7 | openapi | 12 | 100% (12/12) | 75% (9/12) | 25% (3/12) | 0% (0/12) | 25% (3/12) |
| gw/zai/glm-4.7 | schema | 12 | 100% (12/12) | 67% (8/12) | 33% (4/12) | 0% (0/12) | 33% (4/12) |
| gw/zai/glm-4.7 | template | 12 | 92% (11/12) | 55% (6/11) | 25% (3/12) | 17% (2/12) | 42% (5/12) |

## Other counters (per model)
| model | runs | agent API errors | test files tampered | spec fixed but not regenerated (fail) |
|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | 19 | 0 | 1 | 0 |
| gw/deepseek/deepseek-v3.1 | 16 | 0 | 0 | 0 |
| gw/openai/gpt-5.1-codex-max | 14 | 0 | 0 | 0 |
| gw/openai/gpt-5.2 | 24 | 0 | 0 | 0 |
| gw/zai/glm-4.7 | 48 | 0 | 0 | 1 |

Phantom fixes: 69. Of these, edited the generated file: 69; also edited the spec: 0; ran the generator at some point: 0.
