# Evaluation report

> The numbers of this example come from a simulated model.

## What fails in triage_v1

| Case | Answer | Expected | Label |
| ---- | ------ | -------- | ----- |
| KLV-G05 | TECHNICAL | BILLING | `reasoning error` |
| KLV-G09 | Priority HIGH | Priority LOW | `reasoning error` |

The two mistakes have something in common: the model decides with what stands out the most in the ticket, not with what the customer needs.

## The change

In `triage_v2`, I added one instruction about the priorities: decide with the facts, not with the tone. I expect it to fix KLV-G09. KLV-G05 should stay the same, because its problem is the category.

## Comparison

| | triage_v1 | triage_v2 |
| --- | --- | --- |
| Valid | 10/10 | 10/10 |
| Category | 9/10 | 9/10 |
| Priority | 9/10 | 10/10 |
| Total cost | $0.001986 | $0.002191 |
| Median latency | 0.30 s | 0.31 s |

Fixed: KLV-G09. Broken: none.

## Decision

I would use `triage_v2`. It gets one more priority right, 10 instead of 9, and it doesn't break any case. It costs 10% more, which is about $0.02 for every 1,000 tickets. With only 10 cases, one more can be chance, so I would evaluate it again with new angry tickets. Next, I would try a rule for the tickets that have two topics, because KLV-G05 is still wrong.
