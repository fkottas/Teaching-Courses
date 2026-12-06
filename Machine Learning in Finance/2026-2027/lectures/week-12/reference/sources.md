# Sources and replication details

## What we used from the supplied material

- **Gemini Lecture 12 teaching package:** two-input lending example and source data. The CSV and NPY files are unchanged.
- **Perplexity Lecture 12 research package:** complete forward/backward derivations, network-family distinctions, attention cautions and the need for a baseline using the same inputs.
- **Week 12 rebuild:** instructional sequence, speaker notes, charts, Python benchmark, notebook and solved practice. The cover is an original editorial illustration; technical visuals are redrawn or calculated. The sourced textbook figures have their own credits and license terms in [architecture_guide.md](architecture_guide.md).

## Technical reading

| Topic | Source and what to read |
|---|---|
| Networks, derivatives, and backpropagation | [Stanford CS229 notes](https://web.stanford.edu/~mossr/pdf/cs229-ml-notes.pdf#page=95). Use the computational-graph view after completing the worked example. |
| Forward pass, chain rule and backward pass | [Dive into Deep Learning, computational graphs](https://classic.d2l.ai/chapter_multilayer-perceptrons/backprop.html). |
| Gradient descent and the learning rate | [Dive into Deep Learning, gradient descent](https://classic.d2l.ai/chapter_optimization/gd.html). |
| Verify the manual step in PyTorch | [Autograd](https://docs.pytorch.org/tutorials/beginner/basics/autogradqs_tutorial.html) computes gradients; [SGD](https://docs.pytorch.org/docs/stable/generated/torch.optim.SGD.html) updates the parameters. |
| Stable binary cross-entropy | [PyTorch BCEWithLogitsLoss](https://docs.pytorch.org/docs/stable/generated/torch.nn.BCEWithLogitsLoss.html). It takes raw logits; do not apply sigmoid first. |
| Reusing temporal filters | [PyTorch Conv1d](https://docs.pytorch.org/docs/stable/generated/torch.nn.Conv1d.html). The implementation uses cross-correlation with the filter in the given order; check dimension and padding conventions. |
| Recurrent gate equations | [PyTorch GRU](https://docs.pytorch.org/docs/stable/generated/torch.nn.GRU.html) and [PyTorch LSTM](https://docs.pytorch.org/docs/stable/generated/torch.nn.LSTM.html). The GRU notation in our lab and the default PyTorch implementation differ, as described below. |
| Attention and Transformers | [Vaswani et al., 2017](https://arxiv.org/abs/1706.03762), especially scaled dot-product attention, masking and position. |
| Limits of using attention as an explanation | [Jain and Wallace, 2019](https://aclanthology.org/N19-1357/) and [Wiegreffe and Pinter, 2019](https://arxiv.org/abs/1908.04626). Treat attention weights as internal mixing weights; independent checks are needed for faithful attribution. |
| Strong tabular comparators | [Grinsztajn, Oyallon and Varoquaux, 2022](https://arxiv.org/abs/2207.08815). Their tabular benchmark motivates testing simple and tree baselines; it does not determine the winner on our sample. |

## Reference experiment

- Logistic uses scikit-learn's L2-regularized logistic estimator (`C=1`, `max_iter=1000`). Full history adds the same 18 values shown to the GRU, arranged in chronological column order.
- Histogram boosting: 160 rounds, learning rate 0.05, 15 leaves per tree, minimum leaf size 40, L2 regularization 1.0, early stopping disabled. It uses the original five snapshot features.
- NumPy neural baselines: 5–16–1 ReLU MLP and a reset-before GRU with 8 state components. The GRU's logistic head sees the full snapshot plus final state. The GRU implementation multiplies the old state by the reset gate **before** its candidate recurrent transform. PyTorch's documented gate applies to the recurrent candidate **after** its transform and its `z` weights old state.
- Adam with mini-batches of 128, learning rates 0.005 (MLP) and 0.007 (GRU), an L2 gradient penalty of 0.001 on weights, at most 80 epochs, and 10-epoch validation patience. Minimum recorded improvement is `1e-6`. Best MLP and GRU checkpoints are epochs 26 and 17. These were fixed teaching configurations, not an exhaustive tuning contest.
- AUC differences use 600 paired case-level bootstrap resamples within the two test cohorts, with percentile bounds. The procedure holds the time mix and fitted scores fixed. It does not account for between-vintage sampling, model refitting or multiplicity.
- The fixed-count approval exercise ranks by PD, breaks ties with application ID and uses the same payoff for every loan: +€1,140 if approved and nondefault, −€5,400 if approved and default, zero otherwise. It is simulated realized payoff for this set of labels, not expected profit or a live threshold decision.
- Reference run: Python 3.12; NumPy 2.3.5, pandas 2.2.3, SciPy 1.17.0, scikit-learn 1.8.0, Matplotlib 3.10.8. The optional autograd check was run with PyTorch 2.6.0 CPU. Allow minor numeric differences with different runtimes.
