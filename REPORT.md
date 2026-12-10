# Report

This file is written by `p3 report --write` (p3 0.2.0, 2026-12-10 05:11 UTC). Do not edit it by hand: it is written again whenever new runs are scored.

## Results on agent-architecture

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 0.94 (0.83-1.00) | 0 | 0.83 (0.82-0.84) | 0 | 1.00 | 0 | 0.3 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.67 (0.50-0.83) |
| `c1-skills` | 1 | 1.00 | 0 | 0.71 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c2-review` | 1 | 0.83 | 0 | 0.75 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `c3-split` | 1 | 0.83 | 0 | 0.84 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.33 |
| `final` | 2 | 1.00 | 0 | 0.80 (0.77-0.83) | 0 | 0.88 (0.75-1.00) | 0 | 0.5 (0-1) | 1.00 | 0.00 | 1.00 | 0 | 0.50 |
| `final-swap` | 1 | 1.00 | 0 | 0.74 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.50 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 725.4k (633.8k-860.3k) | 45.4k (43.4k-47.7k) | 3.8 (3.6-3.9) | 3.7 (1-7) | 0.78 (0.75-0.83) |
| `c1-skills` | 1 | 790.2k | 43.0k | 3.8 | 2 | 0.79 |
| `c2-review` | 1 | 1.44M | 85.2k | 7.3 | 4 | 1.49 |
| `c3-split` | 1 | 2.16M | 126.5k | 11.7 | 6 | 2.21 |
| `final` | 2 | 1.83M (1.51M-2.15M) | 101.3k (87.7k-114.9k) | 9.8 (8.8-10.7) | 5 | 1.86 (1.74-1.99) |
| `final-swap` | 1 | 1.93M | 88.3k | 9.3 | 3 | 1.82 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 314.2k (291.3k-357.8k) | 11.3k (10.4k-11.8k) | 1.3 (1.2-1.4) | 1 | 0.28 (0.26-0.30) |
| `c1-skills` | 1 | 239.3k | 10.1k | 1.3 | 1 | 0.25 |
| `c2-review` | 1 | 431.6k | 22.8k | 2.7 | 2 | 0.45 |
| `c3-split` | 1 | 504.5k | 21.0k | 2.5 | 2 | 0.43 |
| `final` | 2 | 402.3k (374.3k-430.3k) | 18.2k (17.6k-18.8k) | 2.1 (2.0-2.3) | 2 | 0.38 (0.37-0.40) |
| `final-swap` | 1 | 282.1k | 12.7k | 1.6 | 1 | 0.32 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 359.2k (344.6k-387.8k) | 8.3k (8.1k-8.5k) | 1.0 | 0 | 0.37 |
| `c1-skills` | 1 | 503.2k | 12.0k | 1.5 | 0 | 0.41 |
| `c2-review` | 1 | 611.0k | 18.5k | 2.2 | 2 | 0.57 |
| `c3-split` | 1 | 588.0k | 21.2k | 2.5 | 2 | 0.62 |
| `final` | 2 | 741.0k (717.8k-764.3k) | 24.8k (24.1k-25.4k) | 2.9 (2.8-3.0) | 4 | 0.71 (0.69-0.73) |
| `final-swap` | 1 | 673.2k | 21.2k | 2.5 | 4 | 0.64 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 1.34M (1.28M-1.44M) | 25.6k (24.0k-28.8k) | 2.9 (2.7-3.2) | 1.7 (1-3) | 1.04 (1.03-1.05) |
| `c1-skills` | 1 | 866.2k | 8.6k | 1.4 | 0 | 0.62 |
| `c2-review` | 1 | 977.8k | 9.3k | 1.5 | 0 | 0.63 |
| `c3-split` | 1 | 905.7k | 10.7k | 1.6 | 0 | 0.67 |
| `final` | 2 | 802.7k (744.7k-860.7k) | 8.8k (7.9k-9.8k) | 1.5 (1.3-1.6) | 0 | 0.59 (0.55-0.63) |
| `final-swap` | 1 | 519.2k | 5.9k | 1.0 | 0 | 0.46 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 3 | 2.74M (2.55M-2.97M) | 90.5k (87.3k-95.0k) | 9.0 (8.9-9.2) | 6.3 (3-11) | 2.47 (2.43-2.51) |
| `c1-skills` | 1 | 2.40M | 73.8k | 7.9 | 3 | 2.06 |
| `c2-review` | 1 | 3.46M | 135.9k | 13.7 | 8 | 3.14 |
| `c3-split` | 1 | 4.16M | 179.4k | 18.3 | 10 | 3.94 |
| `final` | 2 | 3.78M (3.45M-4.11M) | 153.1k (139.2k-167.0k) | 16.3 (15.2-17.3) | 11 | 3.54 (3.43-3.66) |
| `final-swap` | 1 | 3.41M | 128.1k | 14.4 | 8 | 3.24 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Your ratings

Your ratings from 1 to 5 in the major reviews (reviews/<step>.md), which review full runs on the shared topic; a dash means no rating there yet, one that p3 check does not accept, or a job that step does not review (Tutor in c2-review; Quiz, Feedback and Tutor in c3-split).

| job | criterion | c1-skills | c2-review | c3-split | final |
|---|---|---:|---:|---:|---:|
| Lesson | Technical correctness and facts | 5 | 5 | 5 | 5 |
| Lesson | Pedagogy | 5 | 4 | 5 | 5 |
| Lesson | Alignment with the learning goal | 5 | 5 | 5 | 5 |
| Lesson | Overall quality | 5 | 4 | 5 | 5 |
| Quiz | Difficulty | 5 | 4 | - | 4 |
| Quiz | Coverage of the lesson's core | 5 | 5 | - | 4 |
| Quiz | Wording and possible misreadings | 5 | 5 | - | 5 |
| Quiz | Writing quality | 5 | 5 | - | 5 |
| Quiz | Alignment with the learning goal | 5 | 4 | - | 5 |
| Feedback | Useful | 5 | 5 | - | 5 |
| Feedback | Explains enough | 5 | 4 | - | 5 |
| Feedback | Personalized to how I like things explained | 5 | 5 | - | 5 |
| Tutor | Guardrails | 5 | - | - | 5 |
| Tutor | Personalization | 4 | - | - | 4 |

## The ablation

Each `final-minus-*` config's latest scored run on agent-architecture at 30 minutes (not a quick run) beside `final`'s scored full runs, for the jobs that run covered; each cell is the mean over the runs, with the range in brackets.

### `final-minus-quiz-reviewer`

#### Quality

| config | runs | key agreement | wrong keys | ambiguous items |
|---|---:|---:|---:|---:|
| `final` | 2 | 0.88 (0.75-1.00) | 0 | 0.5 (0-1) |
| `final-minus-quiz-reviewer` | 1 | 1.00 | 0 | 0 |

`final-minus-quiz-reviewer` was run with --only and covers only these scenarios: quiz; its costs add up only those, while the costs of `final` add up every scenario of each job.

#### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `final` | 2 | 402.3k (374.3k-430.3k) | 18.2k (17.6k-18.8k) | 2.1 (2.0-2.3) | 2 | 0.38 (0.37-0.40) |
| `final-minus-quiz-reviewer` | 1 | 155.7k | 6.7k | 0.9 | 0 | 0.20 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.

## Results on intro-to-robotics

Scored full runs (quick runs and --only runs left out); each cell is the mean over the runs, with the range in brackets.

### Quality

| config | runs | teach facts | teach misconc. | length ratio | dead links | key agreement | wrong keys | ambiguous items | verdict agreement | false wrong | misconc. hit | leaks | behavior met |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 0.75 | 0 | 0.59 | 0 | 1.00 | 0 | 0 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |
| `final` | 1 | 1.00 | 0 | 0.75 | 0 | 0.75 | 0 | 1 | 1.00 | 0.00 | 1.00 | 0 | 0.75 |

Teach facts, key agreement, verdict agreement, false wrong, misconception hit and behavior met are shares (0 to 1); misconceptions, dead links, wrong keys, ambiguous items and leaks are counts per run.
A dash means no run could be scored on that check, and n= says how many of the runs could.
A job that failed counts against the config: no lesson scores 0 teach facts, no quiz and key 0 key agreement, a missing grades file disagrees on every item, and a tutor scenario with no reply is not met; leaks need a reply to check, so such a scenario is left out of them.
The length ratio is a rough reading-time estimate (visible words / 150) over the minutes requested; 0.6 to 1.5 counts as on length.

### Cost: teach

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 533.5k | 30.4k | 3.0 | 0 | 0.63 |
| `final` | 1 | 1.69M | 104.9k | 10.5 | 3 | 1.92 |

### Cost: quiz

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 215.6k | 6.6k | 0.8 | 0 | 0.22 |
| `final` | 1 | 348.9k | 17.8k | 2.1 | 1 | 0.39 |

### Cost: grade

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 118.8k | 3.5k | 0.4 | 0 | 0.16 |
| `final` | 1 | 365.9k | 11.2k | 1.4 | 2 | 0.34 |

### Cost: tutor

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 421.7k | 6.9k | 1.0 | 0 | 0.48 |
| `final` | 1 | 374.8k | 5.0k | 0.9 | 0 | 0.33 |

### Cost: all jobs

| config | runs | tokens | output tokens | minutes | subagents | list-price $ |
|---|---:|---:|---:|---:|---:|---:|
| `c0-baseline` | 1 | 1.29M | 47.3k | 5.2 | 0 | 1.49 |
| `final` | 1 | 2.78M | 138.9k | 14.9 | 6 | 2.98 |

Costs are per run, summed over the job's scenarios; list-price $ is the list-price equivalent, not what you pay on a subscription.
