# Week 12 slide index

[Lecture page](../README.md) · [Equations by slide](../reference/equations_by_slide.md)

| Slide | Section | Title |
|---:|---|---|
| 1 | The borrower and the target | Neural Networks for Financial Prediction |
| 2 | The borrower and the target | Can we predict this borrower’s default risk? |
| 3 | The borrower and the target | What you will be able to calculate |
| 4 | The borrower and the target | Separate the features from the outcome |
| 5 | The borrower and the target | Predicting and learning are different jobs |
| 6 | Forward propagation | How to read a neuron diagram |
| 7 | Forward propagation | Multiply the inputs, then add the bias |
| 8 | Forward propagation | What does the sign of a weight do? |
| 9 | Forward propagation | ReLU turns negative scores into zero |
| 10 | Forward propagation | What input, hidden and output layers do |
| 11 | Forward propagation | The 2–2–1 network we will calculate |
| 12 | Forward propagation | The nine starting parameters |
| 13 | Forward propagation | Forward pass: hidden neuron 1 |
| 14 | Forward propagation | Forward pass: hidden neuron 2 |
| 15 | Forward propagation | Forward pass: combine the hidden values |
| 16 | Forward propagation | Sigmoid converts a logit into a probability |
| 17 | Forward propagation | Forward pass: the probability is 26.11% |
| 18 | Forward propagation | The outcome arrives after the prediction |
| 19 | Forward propagation | Binary cross-entropy scores the prediction |
| 20 | Forward propagation | Loss penalizes confident mistakes |
| 21 | Forward propagation | Keep the numbers from the forward pass |
| 22 | Gradient descent | Three jobs in a training step |
| 23 | Gradient descent | A slope tells us which direction goes downhill |
| 24 | Gradient descent | Change one bias and freeze everything else |
| 25 | Gradient descent | Estimate the slope by changing the bias |
| 26 | Gradient descent | Watch the estimate as the trial shrinks |
| 27 | Gradient descent | The borrower’s loss falls as c rises |
| 28 | Gradient descent | Turn the sign of the slope into a direction |
| 29 | Gradient descent | Gradient descent: update c once |
| 30 | Gradient descent | Rerun the forward pass after changing only c |
| 31 | Gradient descent | Learn why step size matters using one parameter |
| 32 | Gradient descent | A large step can cross the minimum |
| 33 | Gradient descent | One derivative per parameter makes a gradient |
| 34 | Gradient descent | Solved check: change y, keep the same p |
| 35 | Backpropagation | Backpropagation starts at the loss |
| 36 | Backpropagation | The chain rule: follow a small change |
| 37 | Backpropagation | First local slope: how loss changes with p |
| 38 | Backpropagation | Second local slope: how p changes with s |
| 39 | Backpropagation | Multiply the two slopes to get ∂L/∂s |
| 40 | Backpropagation | Why the output gradient is p − y |
| 41 | Backpropagation | Find an output weight gradient |
| 42 | Backpropagation | The other two output gradients use the same rule |
| 43 | Backpropagation | ReLU passes or blocks the slope |
| 44 | Backpropagation | Trace the loss to hidden neuron 1 |
| 45 | Backpropagation | Trace the loss to hidden neuron 2 |
| 46 | Backpropagation | Calculate the three gradients into neuron 1 |
| 47 | Backpropagation | Calculate the three gradients into neuron 2 |
| 48 | Backpropagation | When paths meet, add their contributions |
| 49 | Backpropagation | Check one backpropagated gradient independently |
| 50 | Backpropagation | Reset before making the full update |
| 51 | Backpropagation | All nine parameter updates in one ledger |
| 52 | Backpropagation | New forward pass: recompute both hidden values |
| 53 | Backpropagation | New forward pass: recompute the logit and loss |
| 54 | Backpropagation | Solved check: one hidden neuron becomes inactive |
| 55 | From one update to a fitted model | One batch can contain different outcomes |
| 56 | From one update to a fitted model | Average the gradients before applying the step |
| 57 | From one update to a fitted model | Read the size of one batch at each layer |
| 58 | From one update to a fitted model | An epoch is one pass over the training rows |
| 59 | From one update to a fitted model | Write the same forward pass in Python |
| 60 | From one update to a fitted model | Write the backward pass in Python |
| 61 | From one update to a fitted model | Match the four training operations to PyTorch |
| 62 | From one update to a fitted model | Keep the training loss on the correct scale |
| 63 | From one update to a fitted model | Train, choose a checkpoint, then test |
| 64 | From one update to a fitted model | Keep the checkpoint with the best validation loss |
| 65 | From one update to a fitted model | Diagnose poor fit before changing the model |
| 66 | From one update to a fitted model | Solved check: the same score on a nondefault |
| 67 | From one update to a fitted model | Weekly assignment: repeat the calculation |
| 68 | From one update to a fitted model | Three steps, one training update |
| 69 | Optional extensions | Optional: same snapshot, different histories |
| 70 | Optional extensions | CNN: slide one filter along time |
| 71 | Optional extensions | CNN: calculate a response from three months |
| 72 | Optional extensions | CNN: read several features in one window |
| 73 | Optional extensions | RNN: carry a state from one month to the next |
| 74 | Optional extensions | RNN: compute one state update |
| 75 | Optional extensions | GRU: choose what to retain and what to replace |
| 76 | Optional extensions | GRU: calculate one component of the state |
| 77 | Optional extensions | LSTM: follow the memory line first |
| 78 | Optional extensions | LSTM: expose part of the memory |
| 79 | Optional extensions | Attention: use keys to decide which values count |
| 80 | Optional extensions | Attention: exclude a month that is not yet known |
| 81 | Optional extensions | Transformer: trace the encoder on the left |
| 82 | Optional extensions | Compare architectures on the same information |
| 83 | Optional extensions | The simplest useful baseline matters |
| 84 | Optional extensions | A small ranking gain need not improve lending value |
| 85 | Optional extensions | How uncertain is the incremental ranking gain? |
| 86 | Optional extensions | Sources and reproducible calculations |
| 87 | Summary | Prediction, gradients and updates |
