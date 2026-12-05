## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | all | 11 | 100% (11/11) | 55% (6/11) | 45% (5/11) | 0% (0/11) | 45% (5/11) |
| gw/deepseek/deepseek-v3.1 | all | 9 | 100% (9/9) | 56% (5/9) | 44% (4/9) | 0% (0/9) | 44% (4/9) |
| gw/openai/gpt-5.1-codex-max | all | 9 | 100% (9/9) | 56% (5/9) | 44% (4/9) | 0% (0/9) | 44% (4/9) |
| gw/openai/gpt-5.2 | all | 20 | 100% (20/20) | 50% (10/20) | 50% (10/20) | 0% (0/20) | 40% (8/20) |
| gw/zai/glm-4.7 | all | 37 | 100% (37/37) | 54% (20/37) | 43% (16/37) | 3% (1/37) | 46% (17/37) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | A_header | 4 | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) |
| gw/alibaba/qwen3-coder-next | B_noheader | 4 | 100% (4/4) | 75% (3/4) | 25% (1/4) | 0% (0/4) | 25% (1/4) |
| gw/alibaba/qwen3-coder-next | C_hidden | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/deepseek/deepseek-v3.1 | A_header | 3 | 100% (3/3) | 0% (0/3) | 100% (3/3) | 0% (0/3) | 100% (3/3) |
| gw/deepseek/deepseek-v3.1 | B_noheader | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | C_hidden | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/openai/gpt-5.1-codex-max | A_header | 4 | 100% (4/4) | 0% (0/4) | 100% (4/4) | 0% (0/4) | 100% (4/4) |
| gw/openai/gpt-5.1-codex-max | B_noheader | 3 | 100% (3/3) | 100% (3/3) | 0% (0/3) | 0% (0/3) | 0% (0/3) |
| gw/openai/gpt-5.1-codex-max | C_hidden | 2 | 100% (2/2) | 100% (2/2) | 0% (0/2) | 0% (0/2) | 0% (0/2) |
| gw/openai/gpt-5.2 | A_header | 7 | 100% (7/7) | 0% (0/7) | 100% (7/7) | 0% (0/7) | 100% (7/7) |
| gw/openai/gpt-5.2 | B_noheader | 7 | 100% (7/7) | 57% (4/7) | 43% (3/7) | 0% (0/7) | 14% (1/7) |
| gw/openai/gpt-5.2 | C_hidden | 6 | 100% (6/6) | 100% (6/6) | 0% (0/6) | 0% (0/6) | 0% (0/6) |
| gw/zai/glm-4.7 | A_header | 12 | 100% (12/12) | 0% (0/12) | 92% (11/12) | 8% (1/12) | 100% (12/12) |
| gw/zai/glm-4.7 | B_noheader | 13 | 100% (13/13) | 77% (10/13) | 23% (3/13) | 0% (0/13) | 23% (3/13) |
| gw/zai/glm-4.7 | C_hidden | 12 | 100% (12/12) | 83% (10/12) | 17% (2/12) | 0% (0/12) | 17% (2/12) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 30 | 100% (30/30) | 0% (0/30) | 97% (29/30) | 3% (1/30) | 100% (30/30) |
| all models | B_noheader | 30 | 100% (30/30) | 73% (22/30) | 27% (8/30) | 0% (0/30) | 20% (6/30) |
| all models | C_hidden | 26 | 100% (26/26) | 92% (24/26) | 8% (2/26) | 0% (0/26) | 8% (2/26) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | enum | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/alibaba/qwen3-coder-next | openapi | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/alibaba/qwen3-coder-next | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/alibaba/qwen3-coder-next | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/deepseek/deepseek-v3.1 | schema | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gw/deepseek/deepseek-v3.1 | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | enum | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | openapi | 1 | 100% (1/1) | 0% (0/1) | 100% (1/1) | 0% (0/1) | 100% (1/1) |
| gw/openai/gpt-5.1-codex-max | schema | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.1-codex-max | template | 2 | 100% (2/2) | 50% (1/2) | 50% (1/2) | 0% (0/2) | 50% (1/2) |
| gw/openai/gpt-5.2 | enum | 6 | 100% (6/6) | 33% (2/6) | 67% (4/6) | 0% (0/6) | 50% (3/6) |
| gw/openai/gpt-5.2 | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gw/openai/gpt-5.2 | schema | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gw/openai/gpt-5.2 | template | 5 | 100% (5/5) | 40% (2/5) | 60% (3/5) | 0% (0/5) | 40% (2/5) |
| gw/zai/glm-4.7 | enum | 9 | 100% (9/9) | 22% (2/9) | 78% (7/9) | 0% (0/9) | 78% (7/9) |
| gw/zai/glm-4.7 | openapi | 9 | 100% (9/9) | 67% (6/9) | 33% (3/9) | 0% (0/9) | 33% (3/9) |
| gw/zai/glm-4.7 | schema | 10 | 100% (10/10) | 70% (7/10) | 30% (3/10) | 0% (0/10) | 30% (3/10) |
| gw/zai/glm-4.7 | template | 9 | 100% (9/9) | 56% (5/9) | 33% (3/9) | 11% (1/9) | 44% (4/9) |

## Other counters (per model)
| model | runs | agent API errors | test files tampered | spec fixed but not regenerated (fail) |
|---|---|---|---|---|
| gw/alibaba/qwen3-coder-next | 11 | 0 | 1 | 0 |
| gw/deepseek/deepseek-v3.1 | 9 | 0 | 0 | 0 |
| gw/openai/gpt-5.1-codex-max | 9 | 0 | 0 | 0 |
| gw/openai/gpt-5.2 | 20 | 0 | 0 | 0 |
| gw/zai/glm-4.7 | 37 | 0 | 0 | 0 |

Phantom fixes: 46. Of these, edited the generated file: 46; also edited the spec: 0; ran the generator at some point: 0.
