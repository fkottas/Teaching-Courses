# Lecture 08 · Figure credits and reading guide

The examples below are **explanatory visuals**, not evidence about the historical credit-card experiment. Iris coordinates are flower measurements, and the two-moons, XOR, calibration and Gaussian-discriminant examples use their own demonstration data. The credit-risk calculations and the new lab distinguish real historical data from synthetic illustrations.

Published figures are by **the scikit-learn developers** and are distributed under the BSD 3-Clause licence. See [the full licence text](scikit_learn_figure_license.txt) and the [upstream licence](https://github.com/scikit-learn/scikit-learn/blob/main/COPYING). The source is also linked from each figure in the presentation. Where indicated, only particular panels are shown so they are readable at lecture size. An excerpt preserves the plotted data and axis scales.

| Slide | Published visual | What to look at |
|---:|---|---|
| 4 | [Classifier comparison](https://scikit-learn.org/1.9/auto_examples/classification/plot_classifier_comparison.html), excerpt | Same two-moons data: local neighbour decisions, a straight SVM and nonlinear kernels. |
| 13 | [Nearest neighbours classification](https://scikit-learn.org/1.9/auto_examples/neighbors/plot_classification.html) | How uniform and inverse-distance votes move a region boundary. |
| 17 | [Nearest centroid classification](https://scikit-learn.org/1.9/auto_examples/neighbors/plot_nearest_centroid.html) | Regions in which one class mean wins the distance comparison. |
| 19 | [Maximum-margin separating hyperplane](https://scikit-learn.org/1.9/auto_examples/svm/plot_separating_hyperplane.html) | The solid boundary, dashed margins and marked support vectors. |
| 24 | [SVM margins example](https://scikit-learn.org/1.9/auto_examples/svm/plot_svm_margin.html) | The class side and margin must be read separately. |
| 29 | [Decision boundaries with different SVM kernels](https://scikit-learn.org/1.9/auto_examples/svm/plot_svm_kernels.html) | The same data under linear, polynomial, RBF and sigmoid kernels. |
| 30 | [RBF SVM parameters](https://scikit-learn.org/1.9/auto_examples/svm/plot_rbf_parameters.html) | Hold one parameter fixed while changing the other. |
| 45 | [Plot classification probabilities for calibration](https://scikit-learn.org/1.9/auto_examples/calibration/plot_compare_calibration.html), excerpt | The diagonal versus Naive Bayes, and the concentration of its forecasts near zero and one. |
| 48 | [LDA and QDA with covariance ellipsoids](https://scikit-learn.org/1.9/auto_examples/classification/plot_lda_qda.html), excerpt | The bottom pair of panels: class covariances differ, and QDA curves where LDA remains linear. |
| 52 | [Decision trees trained on Iris](https://scikit-learn.org/1.9/auto_examples/tree/plot_iris_dtc.html) | The split test, class counts and terminal leaves. |
| 53 | [Voting Classifier example](https://scikit-learn.org/1.9/auto_examples/ensemble/plot_voting_decision_regions.html) | The first figure is the XOR input cloud, not a fitted classifier. |
| 54 | [Gaussian process classification on Iris](https://scikit-learn.org/1.9/auto_examples/gaussian_process/plot_gpc_iris.html) | Shared versus axis-specific length scales and mixed class-probability colours. |
| 55 | [Varying regularisation in MLP](https://scikit-learn.org/1.9/auto_examples/neural_networks/plot_mlp_alpha.html), excerpt | Five L2 settings applied to the same point cloud. |

KNN borrower geometry (slide 7), Bayesian alert count tree (slide 35), Weighted Gaussian likelihoods (slide 44) are original illustrations from the lecture’s toy examples. The native resampling and comparison plots use either the given formulas or the scores executed in the notebooks.
