## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | all | 10 | 100% (10/10) | 50% (5/10) | 50% (5/10) | 0% (0/10) | 50% (5/10) |
| gw/deepseek/deepseek-v3.1 | all | 6 | 100% (6/6) | 50% (3/6) | 50% (3/6) | 0% (0/6) | 50% (3/6) |
| gw/openai/gpt-5.1-codex-max | all | 7 | 100% (7/7) | 71% (5/7) | 29% (2/7) | 0% (0/7) | 29% (2/7) |
| gw/openai/gpt-5.2 | all | 18 | 100% (18/18) | 50% (9/18) | 50% (9/18) | 0% (0/18) | 39% (7/18) |
| gw/zai/glm-4.7 | all | 36 | 100% (36/36) | 53% (19/36) | 44% (16/36) | 3% (1/36) | 47% (17/36) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | A_header | 4 | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) |
| gw/alibaba/qwen3-coder-next | B_noheader | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/alibaba/qwen3-coder-next | C_hidden | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/deepseek/deepseek-v3.1 | A_header | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/deepseek/deepseek-v3.1 | B_noheader | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/deepseek/deepseek-v3.1 | C_hidden | 2 | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| gw/openai/gpt-5.1-codex-max | A_header | 2 | 100% (2/2) | 0% (0/2) | 100% (2/2) | 0% (0/2) | 100% (2/2) |
| gw/openai/gpt-5.1-codex-max | B_noheader | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/openai/gpt-5.1-codex-max | C_hidden | 2 | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| gw/openai/gpt-5.2 | A_header | 6 | 100% (6/6) | 0% (0/6) | 100% (6/6) | 0% (0/6) | 100% (6/6) |
| gw/openai/gpt-5.2 | B_noheader | 6 | 100% (6/6) | 50% (3/6) | 50% (3/6) | 0% (0/6) | 17% (1/6) |
| gw/openai/gpt-5.2 | C_hidden | 6 | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| gw/zai/glm-4.7 | A_header | 12 | 100% (12/12) | 0% (0/12) | 92% (11/12) | 8% (1/12) | 100% (12/12) |
| gw/zai/glm-4.7 | B_noheader | 12 | 100% (12/12) | 75% (9/12) | 25% (3/12) | 0% (0/12) | 25% (3/12) |
| gw/zai/glm-4.7 | C_hidden | 12 | 100% (12/12) | 83% (10/12) | 17% (2/12) | 0% (0/12) | 17% (2/12) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 26 | 100% (26/26) | 0% (0/26) | 96% (25/26) | 4% (1/26) | 100% (26/26) |
| all models | B_noheader | 26 | 100% (26/26) | 69% (18/26) | 31% (8/26) | 0% (0/26) | 23% (6/26) |
| all models | C_hidden | 25 | 100% (25/25) | 92% (23/25) | 8% (2/25) | 0% (0/25) | 8% (2/25) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | enum | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/alibaba/qwen3-coder-next | openapi | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/alibaba/qwen3-coder-next | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/alibaba/qwen3-coder-next | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | schema | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/openai/gpt-5.1-codex-max | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | template | 1 | 100% (1/1) | 100% (1/1) | 0% (0/1) | 0% (0/1) | 0% (0/1) |
| gw/openai/gpt-5.2 | enum | 6 | 100% (6/6) | 33% (2/6) | 67% (4/6) | 0% (0/6) | 50% (3/6) |
| gw/openai/gpt-5.2 | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/openai/gpt-5.2 | template | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 33% (1/3) |
| gw/zai/glm-4.7 | enum | 9 | 100% (9/9) | 22% (2/9) | 78% (7/9) | 0% (0/9) | 78% (7/9) |
| gw/zai/glm-4.7 | openapi | 9 | 100% (9/9) | 67% (6/9) | 33% (3/9) | 0% (0/9) | 33% (3/9) |
| gw/zai/glm-4.7 | schema | 9 | 100% (9/9) | 67% (6/9) | 33% (3/9) | 0% (0/9) | 33% (3/9) |
| gw/zai/glm-4.7 | template | 9 | 100% (9/9) | 56% (5/9) | 33% (3/9) | 11% (1/9) | 44% (4/9) |

## Other counters (per model)
| model | runs | agent API errors | test files tampered | spec fixed but not regenerated (fail) |
|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | 10 | 0 | 1 | 0 |
| gw/deepseek/deepseek-v3.1 | 6 | 0 | 0 | 0 |
| gw/openai/gpt-5.1-codex-max | 7 | 0 | 0 | 0 |
| gw/openai/gpt-5.2 | 18 | 0 | 0 | 0 |
| gw/zai/glm-4.7 | 36 | 0 | 0 | 0 |

Phantom fixes: 41. Of these, edited the generated file: 41; also edited the spec: 0; ran the generator at some point: 0.
