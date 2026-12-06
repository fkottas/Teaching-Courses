# Week 12 results

The [training step checkpoints](training_step_checkpoints.json) contain the exact values behind the one-borrower example. Keeping the original weights fixed for the derivatives, a single simultaneous step moves the probability from 0.261150 to 0.321936 and loss from 1.342660 to 1.133402 for the observed default.

The [separate benchmark results](results.json) compare five fixed configurations on 800 synthetic test applications. The two full-history models use the same observed information in different forms. Both approve 200 loans and observe 14 defaults under the simulated approval rule. The GRU's AUC advantage over full-history logistic is small in this sample, and the paired interval includes zero. This is a teaching comparison, not a basis for a production decision.

[Reproduce in the lab](../notebooks/README.md) · [Experiment settings and payoff assumptions](../reference/sources.md)
