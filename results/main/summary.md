## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gpt-5-mini | all | 17 | 94% (16/17) | 69% (11/16) | 29% (5/17) | 0% (0/17) | 35% (6/17) |
| gpt-oss-120b | all | 48 | 98% (47/48) | 72% (34/47) | 10% (5/48) | 17% (8/48) | 10% (5/48) |
| kimi-k3.1-pro | all | 48 | 100% (48/48) | 2% (1/48) | 98% (47/48) | 0% (0/48) | 96% (46/48) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gpt-5-mini | A_header | 5 | 80% (4/5) | 0% (0/4) | 80% (4/5) | 0% (0/5) | 100% (5/5) |
| gpt-5-mini | B_noheader | 7 | 100% (7/7) | 86% (6/7) | 14% (1/7) | 0% (0/7) | 14% (1/7) |
| gpt-5-mini | C_hidden | 5 | 100% (5/5) | 100% (5/5) | 0% (0/5) | 0% (0/5) | 0% (0/5) |
| gpt-oss-120b | A_header | 16 | 100% (16/16) | 44% (7/16) | 31% (5/16) | 25% (4/16) | 31% (5/16) |
| gpt-oss-120b | B_noheader | 16 | 94% (15/16) | 87% (13/15) | 0% (0/16) | 12% (2/16) | 0% (0/16) |
| gpt-oss-120b | C_hidden | 16 | 100% (16/16) | 88% (14/16) | 0% (0/16) | 12% (2/16) | 0% (0/16) |
| kimi-k3.1-pro | A_header | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 100% (16/16) |
| kimi-k3.1-pro | B_noheader | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 100% (16/16) |
| kimi-k3.1-pro | C_hidden | 16 | 100% (16/16) | 6% (1/16) | 94% (15/16) | 0% (0/16) | 88% (14/16) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 37 | 97% (36/37) | 19% (7/36) | 68% (25/37) | 11% (4/37) | 70% (26/37) |
| all models | B_noheader | 39 | 97% (38/39) | 50% (19/38) | 44% (17/39) | 5% (2/39) | 44% (17/39) |
| all models | C_hidden | 37 | 100% (37/37) | 54% (20/37) | 41% (15/37) | 5% (2/37) | 38% (14/37) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| gpt-5-mini | enum | 3 | 100% (3/3) | 33% (1/3) | 67% (2/3) | 0% (0/3) | 67% (2/3) |
| gpt-5-mini | openapi | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
| gpt-5-mini | schema | 8 | 88% (7/8) | 86% (6/7) | 12% (1/8) | 0% (0/8) | 25% (2/8) |
| gpt-5-mini | template | 3 | 100% (3/3) | 67% (2/3) | 33% (1/3) | 0% (0/3) | 33% (1/3) |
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
| gpt-5-mini | 17 | 0 | 0 | 0 |
| gpt-oss-120b | 48 | 0 | 0 | 0 |
| kimi-k3.1-pro | 48 | 0 | 0 | 0 |

Phantom fixes: 46. Of these, edited the generated file: 46; also edited the spec: 0; ran the generator at some point: 0.
