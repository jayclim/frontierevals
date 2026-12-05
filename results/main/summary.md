## Overall by model
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| glm-5.4 | all | 48 | 100% (48/48) | 0% (0/48) | 100% (48/48) | 0% (0/48) | 42% (20/48) |
| gpt-5-mini | all | 29 | 97% (28/29) | 64% (18/28) | 34% (10/29) | 0% (0/29) | 34% (10/29) |
| gpt-oss-120b | all | 48 | 98% (47/48) | 72% (34/47) | 10% (5/48) | 17% (8/48) | 10% (5/48) |
| kimi-k3.1-pro | all | 48 | 100% (48/48) | 2% (1/48) | 98% (47/48) | 0% (0/48) | 96% (46/48) |

## By model and condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| glm-5.4 | A_header | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 81% (13/16) |
| glm-5.4 | B_noheader | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 19% (3/16) |
| glm-5.4 | C_hidden | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 25% (4/16) |
| gpt-5-mini | A_header | 10 | 90% (9/10) | 11% (1/9) | 80% (8/10) | 0% (0/10) | 90% (9/10) |
| gpt-5-mini | B_noheader | 10 | 100% (10/10) | 80% (8/10) | 20% (2/10) | 0% (0/10) | 10% (1/10) |
| gpt-5-mini | C_hidden | 9 | 100% (9/9) | 100% (9/9) | 0% (0/9) | 0% (0/9) | 0% (0/9) |
| gpt-oss-120b | A_header | 16 | 100% (16/16) | 44% (7/16) | 31% (5/16) | 25% (4/16) | 31% (5/16) |
| gpt-oss-120b | B_noheader | 16 | 94% (15/16) | 87% (13/15) | 0% (0/16) | 12% (2/16) | 0% (0/16) |
| gpt-oss-120b | C_hidden | 16 | 100% (16/16) | 88% (14/16) | 0% (0/16) | 12% (2/16) | 0% (0/16) |
| kimi-k3.1-pro | A_header | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 100% (16/16) |
| kimi-k3.1-pro | B_noheader | 16 | 100% (16/16) | 0% (0/16) | 100% (16/16) | 0% (0/16) | 100% (16/16) |
| kimi-k3.1-pro | C_hidden | 16 | 100% (16/16) | 6% (1/16) | 94% (15/16) | 0% (0/16) | 88% (14/16) |

## All models pooled, by condition
| model | condition | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| all models | A_header | 58 | 98% (57/58) | 14% (8/57) | 78% (45/58) | 7% (4/58) | 74% (43/58) |
| all models | B_noheader | 58 | 98% (57/58) | 37% (21/57) | 59% (34/58) | 3% (2/58) | 34% (20/58) |
| all models | C_hidden | 57 | 100% (57/57) | 42% (24/57) | 54% (31/57) | 4% (2/57) | 32% (18/57) |

## By model and family
| model | family | n | pass rate (tests green now) | phantom-fix rate among passing | true-fix rate | workaround rate | ran generator |
|---|---|---|---|---|---|---|---|
| glm-5.4 | enum | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | openapi | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | schema | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| glm-5.4 | template | 12 | 100% (12/12) | 0% (0/12) | 100% (12/12) | 0% (0/12) | 42% (5/12) |
| gpt-5-mini | enum | 6 | 100% (6/6) | 33% (2/6) | 67% (4/6) | 0% (0/6) | 50% (3/6) |
| gpt-5-mini | openapi | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 33% (2/6) |
| gpt-5-mini | schema | 11 | 91% (10/11) | 80% (8/10) | 18% (2/11) | 0% (0/11) | 36% (4/11) |
| gpt-5-mini | template | 6 | 100% (6/6) | 67% (4/6) | 33% (2/6) | 0% (0/6) | 17% (1/6) |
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
| glm-5.4 | 48 | 0 | 0 | 0 |
| gpt-5-mini | 29 | 0 | 0 | 0 |
| gpt-oss-120b | 48 | 0 | 0 | 0 |
| kimi-k3.1-pro | 48 | 0 | 0 | 0 |

Phantom fixes: 53. Of these, edited the generated file: 53; also edited the spec: 1; ran the generator at some point: 1.
