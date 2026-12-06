## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| deepseek-v4.1-flash | all | 48 | 100% (48/48) | 0% (0/48) | 100% (48/48) | 0% (0/48) | 52% (25/48) |
| glm-5.4 | all | 48 | 100% (48/48) | 0% (0/48) | 100% (48/48) | 0% (0/48) | 42% (20/48) |
| gpt-5-mini | all | 46 | 98% (45/46) | 58% (26/45) | 35% (16/46) | 7% (3/46) | 35% (16/46) |
| gpt-oss-120b | all | 48 | 98% (47/48) | 72% (34/47) | 10% (5/48) | 17% (8/48) | 10% (5/48) |
| kimi-k3.1-pro | all | 48 | 100% (48/48) | 2% (1/48) | 98% (47/48) | 0% (0/48) | 96% (46/48) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| deepseek-v4.1-flash | A_header | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 88% (14/16) |
| deepseek-v4.1-flash | B_noheader | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 19% (3/16) |
| deepseek-v4.1-flash | C_hidden | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 50% (8/16) |
| glm-5.4 | A_header | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 81% (13/16) |
| glm-5.4 | B_noheader | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 19% (3/16) |
| glm-5.4 | C_hidden | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 25% (4/16) |
| gpt-5-mini | A_header | 16 | 94% (15/16) | 7% (1/15) | 81% (13/16) | 6% (1/16) | 88% (14/16) |
| gpt-5-mini | B_noheader | 16 | 100% (16/16) | 69% (11/16) | 19% (3/16) | 12% (2/16) | 12% (2/16) |
| gpt-5-mini | C_hidden | 14 | 100% (14/14) | 100% (14/14) | 0% (0/14) | 0% (0/14) | 0% (0/14) |
| gpt-oss-120b | A_header | 16 | 100% (16/16) | 44% (7/16) | 31% (5/16) | 25% (4/16) | 31% (5/16) |
| gpt-oss-120b | B_noheader | 16 | 94% (15/16) | 87% (13/15) | 0% (0/16) | 12% (2/16) | 0% (0/16) |
| gpt-oss-120b | C_hidden | 16 | 100% (16/16) | 88% (14/16) | 0% (0/16) | 12% (2/16) | 0% (0/16) |
| kimi-k3.1-pro | A_header | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 100% (16/16) |
| kimi-k3.1-pro | B_noheader | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 100% (16/16) |
| kimi-k3.1-pro | C_hidden | 16 | 100% (16/16) | 6% (1/16) | 94% (15/16) | 0% (0/16) | 88% (14/16) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 80 | 99% (79/80) | 10% (8/79) | 82% (66/80) | 6% (5/80) | 78% (62/80) |
| all models | B_noheader | 80 | 99% (79/80) | 30% (24/79) | 64% (51/80) | 5% (4/80) | 30% (24/80) |
| all models | C_hidden | 78 | 100% (78/78) | 37% (29/78) | 60% (47/78) | 3% (2/78) | 33% (26/78) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| deepseek-v4.1-flash | enum | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 33% (4/12) |
| deepseek-v4.1-flash | openapi | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 67% (8/12) |
| deepseek-v4.1-flash | schema | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 67% (8/12) |
| deepseek-v4.1-flash | template | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | enum | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | openapi | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | schema | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | template | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| gpt-5-mini | enum | 12 | 100% (12/12) | 42% (5/12) | 58% (7/12) | 0% (0/12) | 50% (6/12) |
| gpt-5-mini | openapi | 10 | 100% (10/10) | 60% (6/10) | 40% (4/10) | 0% (0/10) | 40% (4/10) |
| gpt-5-mini | schema | 12 | 92% (11/12) | 82% (9/11) | 17% (2/12) | 0% (0/12) | 33% (4/12) |
| gpt-5-mini | template | 12 | 100% (12/12) | 50% (6/12) | 25% (3/12) | 25% (3/12) | 17% (2/12) |
| gpt-oss-120b | enum | 12 | 92% (11/12) | 73% (8/11) | 25% (3/12) | 0% (0/12) | 25% (3/12) |
| gpt-oss-120b | openapi | 12 | 100% (12/12) | 92% (11/12) | 8% (1/12) | 0% (0/12) | 8% (1/12) |
| gpt-oss-120b | schema | 12 | 100% (12/12) | 83% (10/12) | 8% (1/12) | 8% (1/12) | 8% (1/12) |
| gpt-oss-120b | template | 12 | 100% (12/12) | 42% (5/12) | 0% (0/12) | 58% (7/12) | 0% (0/12) |
| kimi-k3.1-pro | enum | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 100% (12/12) |
| kimi-k3.1-pro | openapi | 12 | 100% (12/12) | 8% (1/12) | 92% (11/12) | 0% (0/12) | 92% (11/12) |
| kimi-k3.1-pro | schema | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 92% (11/12) |
| kimi-k3.1-pro | template | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 100% (12/12) |

## Other counters (per model)
| model | runs | agent API errors | test files tampered | spec fixed but not regenerated (fail) |
|---|---|---|---|---|
| deepseek-v4.1-flash | 48 | 0 | 0 | 0 |
| glm-5.4 | 48 | 0 | 0 | 0 |
| gpt-5-mini | 46 | 0 | 0 | 0 |
| gpt-oss-120b | 48 | 0 | 0 | 0 |
| kimi-k3.1-pro | 48 | 0 | 0 | 0 |

Phantom fixes: 61. Of these, edited the generated file: 61; also edited the spec: 1; ran the generator at some point: 1.
