# Week 11 numerical results

[`worked_results.json`](worked_results.json) contains the unrounded lecture results. Read it alongside the [figure gallery](../figures/README.md), [mathematics](../reference/mathematics.md) and [data dictionary](../data/data_dictionary.md).

| Question | Reference result |
|---|---|
| Replay with the correct input | 15.96% predicted default risk, compared with 9.29% in production |
| Outcome sample | 3,152 mature booked loans in the observed-label file |
| July forecast comparison | Same 483 loans: 31.11 expected defaults originally, 38.12 after the update, 49 observed |
| Fixed 12% cap on July applications | 483 selected on the original scale, 403 on the adjusted scale |
| Stress the original July book | €347,162 baseline expected net to €105,626 at 1.60× PD and 65% LGD |

These are classroom checks, not solutions to the new risk bands and 11.5% cap in the assignment. To regenerate, see the [Python instructions](../code/README.md).

[Back to Week 11](../README.md)
