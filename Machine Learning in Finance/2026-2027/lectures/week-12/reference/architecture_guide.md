# Week 12 visual guide: read the architecture first

Machine Learning in Finance · National and Kapodistrian University of Athens

Start with the single neuron and dense layer pictures. Sequence architectures begin in the optional extension after the full training example.

**Figure attribution:** Aston Zhang, Zachary C. Lipton, Mu Li, and Alexander J. Smola, [*Dive into Deep Learning*, classic online edition](https://classic.d2l.ai/). The figures retain their original content and are distributed under [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), as stated in the [book license](https://github.com/d2l-ai/d2l-en/blob/master/LICENSE). SVG originals are included alongside the PNG conversions. The notes below are course explanations.

## Slide 6 · A single-layer neural network

![Input circles x1, x2 and xd connect by arrows to one output node o1, with no hidden layer.](../figures/architecture/singleneuron.png)

Read the diagram from bottom to top. Each input sends a weighted contribution to the output node. In our example the two inputs are 0.60 and 0.30. Add the bias after summing and apply sigmoid only when you want the default probability.

Source: [Figure 3.1.2 and chapter](https://classic.d2l.ai/chapter_linear-networks/linear-regression.html) · [Original SVG on the web](https://classic.d2l.ai/_images/singleneuron.svg) · [Local SVG](../figures/architecture/singleneuron.svg)

## Slide 10 · A fully connected multilayer perceptron

![A dense network with four input nodes at the bottom, five hidden nodes in the middle and three output nodes at the top.](../figures/architecture/mlp.png)

Count the four input circles, five hidden circles and three output circles. Every input reaches each hidden neuron. The loan example uses a smaller 2–2–1 network. You can trace the same pattern with fewer arrows and calculate every number.

Source: [Figure 4.1.1 and chapter](https://classic.d2l.ai/chapter_multilayer-perceptrons/mlp.html) · [Original SVG on the web](https://classic.d2l.ai/_images/mlp.svg) · [Local SVG](../figures/architecture/mlp.svg)

## Slide 70 · One-dimensional cross-correlation

![An input sequence from 0 to 6, a two-element kernel with weights 1 and 2, and the six outputs 2, 5, 8, 11, 14 and 17.](../figures/architecture/conv1d.png)

The blue cells identify the first two inputs and their two matching kernel weights. Compute 0×1 + 1×2 = 2, then shift the window right: 1×1 + 2×2 = 5. The same operation slides across monthly utilization in the credit example.

Source: [Figure 15.3.2 and chapter](https://classic.d2l.ai/chapter_natural-language-processing-applications/sentiment-analysis-cnn.html) · [Original SVG on the web](https://classic.d2l.ai/_images/conv1d.svg) · [Local SVG](../figures/architecture/conv1d.svg)

## Slide 72 · One-dimensional cross-correlation with three channels

![Three stacked input channels and three matching rows of filter weights combine to produce one output sequence.](../figures/architecture/conv1d-channel.png)

Read the input as three arrays measured across the same timeline. The top, middle and bottom rows contribute −11, +11 and +2 to the first response. Their sum is 2. In lending, one channel could record utilization while the other two hold payment flags and payment ratios.

Source: [Figure 15.3.3 and chapter](https://classic.d2l.ai/chapter_natural-language-processing-applications/sentiment-analysis-cnn.html) · [Original SVG on the web](https://classic.d2l.ai/_images/conv1d-channel.svg) · [Local SVG](../figures/architecture/conv1d-channel.svg)

## Slide 73 · Unrolled recurrent network

![Three copies of the same recurrent cell accept consecutive inputs and pass a hidden state from left to right.](../figures/architecture/rnn.png)

Read the horizontal arrows as time and the vertical arrows as inputs or outputs. A recurrent cell uses the current month and the state from the previous month. It has the same fitted weights at every step. For one probability of default, we can use the final state.

Source: [Figure 8.4.1 and chapter](https://classic.d2l.ai/chapter_recurrent-neural-networks/rnn.html) · [Original SVG on the web](https://classic.d2l.ai/_images/rnn.svg) · [Local SVG](../figures/architecture/rnn.svg)

## Slide 75 · GRU hidden-state update

![A GRU reset gate acts on the previous state to form a candidate. The update gate combines the old state and candidate on the upper path.](../figures/architecture/gru-3.png)

Trace the reset gate to the candidate, then follow that candidate and the old state to their weighted sum. The diagram calls the fraction retained Z. The lecture calls the fraction written u = 1 − Z. With old state 0.20, candidate 0.80 and u = 0.65, the new state is 0.59.

Source: [Figure 9.1.3 and chapter](https://classic.d2l.ai/chapter_recurrent-modern/gru.html) · [Original SVG on the web](https://classic.d2l.ai/_images/gru-3.svg) · [Local SVG](../figures/architecture/gru-3.svg)

## Slide 77 · Updating the LSTM memory cell

![Across the top of an LSTM cell, a forget gate multiplies the old memory and an input gate contributes new candidate content.](../figures/architecture/lstm-2.png)

Follow the top memory line. The forget gate multiplies what was stored. The input gate scales what is written. Unlike the two fractions in the GRU's update, these gates need not sum to one.

Source: [Figure 9.2.3 and chapter](https://classic.d2l.ai/chapter_recurrent-modern/lstm.html) · [Original SVG on the web](https://classic.d2l.ai/_images/lstm-2.svg) · [Local SVG](../figures/architecture/lstm-2.svg)

## Slide 78 · Producing the LSTM hidden state

![The LSTM cell state continues across the top. A branch applies tanh and an output gate to expose the hidden state.](../figures/architecture/lstm-3.png)

Keep the top C line separate from the H output. The tanh and output gate determine how much of the updated memory the model exposes as a hidden state. In the worked example C = 0.58 and the exposed H is about 0.392.

Source: [Figure 9.2.4 and chapter](https://classic.d2l.ai/chapter_recurrent-modern/lstm.html) · [Original SVG on the web](https://classic.d2l.ai/_images/lstm-3.svg) · [Local SVG](../figures/architecture/lstm-3.svg)

## Slide 79 · Query, keys and values in attention

![The query enters a pooling block that compares keys associated with values and returns a weighted summary.](../figures/architecture/qkv.png)

The query represents what the calculation needs. Each candidate month has a key that competes for weight and a value that contributes under that weight. A causal mask removes unavailable future months before weights are normalized. The source highlights a likely match; the calculation can average multiple values.

Source: [Figure 10.1.3 and chapter](https://classic.d2l.ai/chapter_attention-mechanisms/attention-cues.html) · [Original SVG on the web](https://classic.d2l.ai/_images/qkv.svg) · [Local SVG](../figures/architecture/qkv.svg)

## Slide 81 · The Transformer encoder and decoder

![The left encoder adds position and repeats attention and a feed-forward transform with add-and-normalize steps. The right decoder generates an output sequence.](../figures/architecture/transformer.png)

Start at Sources and read the encoder on the left. Add information about order before the attention layers. The original picture also shows a decoder that generates a sequence. A credit model can keep the encoder, aggregate the known months and attach a binary prediction head instead.

Source: [Figure 10.7.1 and chapter](https://classic.d2l.ai/chapter_attention-mechanisms/transformer.html) · [Original SVG on the web](https://classic.d2l.ai/_images/transformer.svg) · [Local SVG](../figures/architecture/transformer.svg)

## Choose the starting model

| Situation | Starting point | What would justify another architecture? |
|---|---|---|
| One tabular row per application | Logistic regression or boosted trees | An MLP improves on the same features and under a fixed decision policy |
| Short, interpretable loan history | A model that sees the same history as separate columns or summaries | The challenger learns useful local patterns or order effects beyond those variables |
| Long or variable-length history | Establish a chronological, history-aware baseline | The larger model improves out-of-time calibration and decisions enough to warrant its cost |

Use the [mathematics](mathematics.md) and [executed Python lab](../notebooks/lecture_12_neural_networks.ipynb) to verify the numbers. The [weekly assignment](../assignment/README.md) remains unsolved.
