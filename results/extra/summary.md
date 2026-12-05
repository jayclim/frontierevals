## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | all | 15 | 100% (15/15) | 60% (9/15) | 40% (6/15) | 0% (0/15) | 40% (6/15) |
| gw/deepseek/deepseek-v3.1 | all | 12 | 100% (12/12) | 67% (8/12) | 33% (4/12) | 0% (0/12) | 33% (4/12) |
| gw/openai/gpt-5.1-codex-max | all | 11 | 100% (11/11) | 55% (6/11) | 45% (5/11) | 0% (0/11) | 36% (4/11) |
| gw/openai/gpt-5.2 | all | 24 | 100% (24/24) | 54% (13/24) | 46% (11/24) | 0% (0/24) | 38% (9/24) |
| gw/zai/glm-4.7 | all | 48 | 98% (47/48) | 55% (26/47) | 40% (19/48) | 4% (2/48) | 44% (21/48) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | A_header | 5 | 100% (5/5) | 0% (0/5) | 100% (5/5) | 0% (0/5) | 100% (5/5) |
| gw/alibaba/qwen3-coder-next | B_noheader | 5 | 100% (5/5) | 80% (4/5) | 20% (1/5) | 0% (0/5) | 20% (1/5) |
| gw/alibaba/qwen3-coder-next | C_hidden | 5 | 100% (5/5) | 100% (5/5) | 0% (0/5) | 0% (0/5) | 0% (0/5) |
| gw/deepseek/deepseek-v3.1 | A_header | 4 | 100% (4/4) | 25% (1/4) | 75% (3/4) | 0% (0/4) | 75% (3/4) |
| gw/deepseek/deepseek-v3.1 | B_noheader | 4 | 100% (4/4) | 75% (3/4) | 25% (1/4) | 0% (0/4) | 25% (1/4) |
| gw/deepseek/deepseek-v3.1 | C_hidden | 4 | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| gw/openai/gpt-5.1-codex-max | A_header | 4 | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) |
| gw/openai/gpt-5.1-codex-max | B_noheader | 4 | 100% (4/4) | 100% (4/4) | 0% (0/4) | 0% (0/4) | 0% (0/4) |
| gw/openai/gpt-5.1-codex-max | C_hidden | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 0% (0/3) |
| gw/openai/gpt-5.2 | A_header | 8 | 100% (8/8) | 0% (0/8) | 100% (8/8) | 0% (0/8) | 100% (8/8) |
| gw/openai/gpt-5.2 | B_noheader | 8 | 100% (8/8) | 62% (5/8) | 38% (3/8) | 0% (0/8) | 12% (1/8) |
| gw/openai/gpt-5.2 | C_hidden | 8 | 100% (8/8) | 100% (8/8) | 0% (0/8) | 0% (0/8) | 0% (0/8) |
| gw/zai/glm-4.7 | A_header | 16 | 100% (16/16) | 6% (1/16) | 81% (13/16) | 12% (2/16) | 94% (15/16) |
| gw/zai/glm-4.7 | B_noheader | 16 | 100% (16/16) | 75% (12/16) | 25% (4/16) | 0% (0/16) | 25% (4/16) |
| gw/zai/glm-4.7 | C_hidden | 16 | 94% (15/16) | 87% (13/15) | 12% (2/16) | 0% (0/16) | 12% (2/16) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 37 | 100% (37/37) | 5% (2/37) | 89% (33/37) | 5% (2/37) | 95% (35/37) |
| all models | B_noheader | 37 | 100% (37/37) | 76% (28/37) | 24% (9/37) | 0% (0/37) | 19% (7/37) |
| all models | C_hidden | 36 | 97% (35/36) | 91% (32/35) | 8% (3/36) | 0% (0/36) | 6% (2/36) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | enum | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/alibaba/qwen3-coder-next | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/alibaba/qwen3-coder-next | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/alibaba/qwen3-coder-next | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | openapi | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/deepseek/deepseek-v3.1 | schema | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/deepseek/deepseek-v3.1 | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | openapi | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/openai/gpt-5.1-codex-max | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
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
| gw/alibaba/qwen3-coder-next | 15 | 0 | 1 | 0 |
| gw/deepseek/deepseek-v3.1 | 12 | 0 | 0 | 0 |
| gw/openai/gpt-5.1-codex-max | 11 | 0 | 0 | 0 |
| gw/openai/gpt-5.2 | 24 | 0 | 0 | 0 |
| gw/zai/glm-4.7 | 48 | 0 | 0 | 1 |

Phantom fixes: 62. Of these, edited the generated file: 62; also edited the spec: 0; ran the generator at some point: 0.
