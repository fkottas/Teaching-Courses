#!/usr/bin/env python3
"""Reproduce the 10 Python figures for Lecture 10. Run from the student folder."""
# %% Setup — one score, two inputs
# > These are fictional lending examples. The score is a probability of default (PD) written as a percentage: r = 8 means 8%, not the fraction 8. Differences are percentage points (pp).
# > The first four examples use the same two-split scoring rule. We fit it from 400 constructed observations and confirm the four leaf predictions. Integrated Gradients uses a separate differentiable-almost-everywhere toy network.
import json
import os
from math import comb
from pathlib import Path
from itertools import product

import numpy as np
import matplotlib
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Rectangle
from sklearn.tree import DecisionTreeClassifier

INK, MUTED, TEAL, RUST = "#172D3F", "#475D6B", "#116C60", "#A34C31"
LINE, MINT, SAND, PAPER, WHITE = "#CAD7D8", "#E1F0EC", "#F8E8DD", "#FCFAF5", "#FFFFFF"
plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11.5,
    "figure.facecolor": PAPER, "axes.facecolor": PAPER, "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": LINE, "axes.linewidth": 1.1, "grid.color": LINE,
    "grid.alpha": .65, "axes.axisbelow": True, "svg.fonttype": "path",
    "svg.hashsalt": "nkua-lecture-10", "savefig.facecolor": PAPER,
})
output_dir = Path(os.environ.get("LECTURE_FIGURES", "python_explainer_figures"))
results = {}
rendered = []


def new_figure(figsize=(7.8, 3.25)):
    return plt.figure(figsize=figsize)


def emit(fig, name):
    """Write matching PNG and vector copies. Notebook displays the same figure."""
    rendered.append((name, fig))
    if globals().get("WRITE_FIGURES", True):
        output_dir.mkdir(parents=True, exist_ok=True)
        fig.savefig(output_dir / (name + ".png"), dpi=168, metadata={"Software": "Matplotlib"})
        fig.savefig(output_dir / (name + ".svg"), metadata={"Date": None})
    if globals().get("SHOW_FIGURES", False):
        from IPython.display import display as display_figure
        display_figure(fig)
    plt.close(fig)


def panel(ax, x, y, w, h, face, edge=LINE):
    ax.add_patch(FancyBboxPatch((x, y), w, h,
                 boxstyle="round,pad=0.012,rounding_size=0.018",
                 ec=edge, lw=1.35, fc=face, zorder=2))


def canvas(ax):
    ax.set(xlim=(0, 1), ylim=(0, 1))
    ax.axis("off")


def raked_bar(ax, x, low, high, color, label, y_text, text_color=INK):
    ax.bar(x, high-low, width=.47, bottom=low, color=color, zorder=3)
    ax.text(x, y_text, label, ha="center", va="bottom", color=text_color,
            fontsize=12, weight="bold", zorder=4)


profiles = np.asarray(list(product([0, 1], repeat=2)))
events = [2, 3, 4, 8]
train_x = np.repeat(profiles, 100, axis=0)
train_y = np.concatenate([np.r_[np.ones(n), np.zeros(100-n)] for n in events])
fitted_tree = DecisionTreeClassifier(max_depth=2, random_state=10).fit(train_x, train_y)


def predict(high_use, past_late):
    return 100 * fitted_tree.predict_proba([[high_use, past_late]])[0, 1]


def score(utilization, past_late):
    return predict(int(utilization >= 60.0), int(past_late))


def two_shares(v):
    empty, use, late, full = v
    return np.array([((use-empty) + (full-late))/2, ((late-empty) + (full-use))/2])


baseline = np.array([0, 0])
target = np.array([1, 1])
assert np.allclose([predict(*p) for p in profiles], events)
print("Leaf defaults / 100 training loans for [low/no, low/late, high/no, high/late]:", events)

# %% 01 — KernelSHAP: weighted regression on the four masks (slides 68–69)
# > Mask 0 means take the feature from donor D01; mask 1 uses the feature from the loan R04. The two endpoint masks are exact constraints. The Shapley kernel determines weights for the middle masks.
# > Let a be the utilization term, so the late-payment term is 6 - a. Plot J(a) from the two weighted squared errors. The minimum, not the height of the curve, gives the feature credit.
def masked_prediction(mask, donor):
    return predict(*np.where(mask, target, donor))


masks = np.array([[0, 0], [1, 0], [0, 1], [1, 1]])
observed = np.array([masked_prediction(mask, baseline) for mask in masks])
m = masks.shape[1]
k = 1
weight = (m-1) / (comb(m, k)*k*(m-k))
base, obs_use, obs_late, full = observed
gap = full-base
design = np.array([[1.0], [-1.0]])
z = np.array([obs_use-base, obs_late-base-gap])
a = np.linalg.lstsq(design*np.sqrt(weight), z*np.sqrt(weight), rcond=None)[0][0]
shares = np.array([a, gap-a])
fitted_middle = base+shares
assert np.allclose(shares, two_shares(observed))
assert np.isclose(base+sum(shares), full)

fig = new_figure(figsize=(7.8, 3.00))
ax = fig.add_axes([.03, .02, .94, .94])
canvas(ax)
for x, label in [(.22, "Which inputs\nare from R04?"), (.49, "Utilization"), (.66, "Past late"), (.80, "Model PD"), (.94, "Fit")]:
    ax.text(x, .92, label, ha="right" if x==.22 else "center", va="center", weight="bold", fontsize=10.4)
for j, (name, mask, value) in enumerate(zip(["None", "Utilization only", "Late only", "Both"], masks, observed)):
    cy = .72-.195*j
    ax.add_patch(Rectangle((.02, cy-.078), .975, .156, color=MINT if j in (0, 3) else WHITE, zorder=0))
    ax.text(.20, cy, name, ha="right", va="center", fontsize=11.2, weight="bold")
    for pos, chosen in zip([.49, .66], mask):
        ax.text(pos, cy, "R04" if chosen else "D01", color=TEAL if chosen else MUTED,
                ha="center", va="center", fontsize=10.9, weight="bold" if chosen else "normal")
    ax.text(.80, cy, f"{value:g}%", ha="center", va="center", weight="bold", fontsize=12)
    ax.text(.94, cy, "Exact" if j in (0, 3) else "w = ½", ha="center", va="center", fontsize=10.6)
ax.text(.024, .023, "D01 supplies the low-use and no-late inputs.", color=MUTED, fontsize=9.8)
emit(fig, "68_kernelshap_masks")

def objective(a_grid):
    return weight*((a_grid-z[0])**2 + (-a_grid-z[1])**2)


f = new_figure()
ax = f.add_axes([.11, .23, .83, .67])
grid = np.linspace(0, 6, 301)
ax.plot(grid, objective(grid), color=TEAL, lw=2.75, zorder=4)
ax.axvline(a, 0, (objective(a)-1)/15, ls="--", color=RUST, lw=1.55)
ax.scatter([a], [objective(a)], s=72, c=RUST, zorder=5, edgecolors=WHITE, linewidths=1.1)
ax.annotate(f"Minimum\na = {a:g} pp, J(a) = {objective(a):g} pp²",
            xy=(a, objective(a)), xytext=(3.44, 10.1), ha="left", va="center",
            color=INK, fontsize=11.0, weight="bold",
            arrowprops=dict(arrowstyle="-|>", color=RUST, lw=1.2, shrinkB=5))
ax.set(xlim=(0, 6), ylim=(1, 16), xticks=np.arange(0, 7), yticks=[2, 6, 10, 14],
       xlabel="Trial utilization contribution, a (pp)", ylabel="Weighted squared error (pp²)")
ax.grid(axis="y")
emit(f, "69_kernelshap_objective")
results["KernelSHAP"] = {
    "scores_none_use_late_both_pct": observed.tolist(), "middle_weights": [weight, weight],
    "base_pct": float(base), "contributions_pp": shares.tolist(), "score_pct": float(full),
    "fitted_middle_pct": fitted_middle.tolist(),
    "fitted_minus_original_middle_pp": (fitted_middle-observed[1:3]).tolist(),
    "minimum_loss_pp_squared": float(objective(a)),
}
print(results["KernelSHAP"])

# %% 02 — TreeSHAP: branch counts and a waterfall (slides 70–71)
# > To evaluate a mask in this fitted tree, take just the observed branch if the split feature is revealed. Otherwise follow both branches, weighting them by their fractions of parent training records.
# > This code enumerates the masks of a two-input tree to make the TreeSHAP path-dependent calculation visible. Production TreeSHAP uses a more efficient tree-specific algorithm. Its reference convention must still be stated.
t = fitted_tree.tree_


def tree_value(node, mask):
    left, right = t.children_left[node], t.children_right[node]
    if left == right:                       # Terminal leaf
        values = t.value[node, 0]
        return 100*values[1]/values.sum()
    feature = t.feature[node]
    if mask[feature]:
        child = left if target[feature] <= t.threshold[node] else right
        return tree_value(child, mask)
    p_left = t.weighted_n_node_samples[left]/t.weighted_n_node_samples[node]
    return p_left*tree_value(left, mask)+(1-p_left)*tree_value(right, mask)


v = np.array([tree_value(0, mask) for mask in masks])
tree_share = two_shares(v)
assert np.allclose(v, [4.25, 6.0, 5.5, 8.0])
assert np.isclose(v[0]+tree_share.sum(), v[-1])
# A matched-background control: replace every hidden input using each balanced
# donor once, then average per mask. This agrees only in this constructed example.
matched_masks = np.array([np.mean([masked_prediction(mask, row) for row in profiles])
                          for mask in masks])
matched_weighted_fit = np.linalg.lstsq(
    design*np.sqrt(weight), np.sqrt(weight)*np.array([
        matched_masks[1]-matched_masks[0], matched_masks[2]-matched_masks[3]
    ]), rcond=None)[0][0]
assert np.allclose(matched_masks, v) and np.isclose(matched_weighted_fit, tree_share[0])

fig = new_figure(figsize=(7.8, 3.23))
ax = fig.add_axes([.016, .025, .968, .95])
canvas(ax)
left, right = t.children_left[0], t.children_right[0]
positions = {0: (.50, .81), left: (.235, .50), right: (.765, .50)}
for node, child_x in zip([left, right], [(0.113, .357), (.643, .887)]):
    positions[t.children_left[node]] = (child_x[0], .17)
    positions[t.children_right[node]] = (child_x[1], .17)
path_nodes = {0, right, t.children_left[right], t.children_right[right]}
for parent in [0, left, right]:
    for side, child in enumerate([t.children_left[parent], t.children_right[parent]]):
        cx, cy = positions[child]
        px, py = positions[parent]
        active = child in path_nodes
        ax.plot([px, cx], [py, cy], lw=2.05 if active else 1.1,
                color=TEAL if active else LINE, zorder=1)
        if parent == 0:
            ax.text(.26 if side==0 else .74, .694, "Below 60%" if side==0 else "60% or higher",
                    ha="center", va="center", fontsize=10.0, color=TEAL if active else MUTED,
                    weight="bold" if active else "normal")
        else:
            ax.text(cx, .325, "No late" if side==0 else "Late", ha="center", va="center",
                    color=TEAL if active else MUTED, fontsize=9.8)
for node, (x, y) in positions.items():
    active = node in path_nodes
    n = t.n_node_samples[node]
    if t.children_left[node] != t.children_right[node]:
        header = "Utilization?" if node==0 else "Past late?"
        label = f"{n} loans"
    else:
        p = tree_value(node, [0, 0])
        header = f"{int(round(n*p/100))}/{n} defaults"
        label = f"{p:g}% PD"
    panel(ax, x-.102, y-.083, .204, .166, MINT if active else WHITE, TEAL if active else LINE)
    ax.text(x, y+.034, header, ha="center", va="center", fontsize=10.45, weight="bold")
    ax.text(x, y-.033, label, ha="center", va="center", fontsize=10.15, color=TEAL if active else MUTED)
ax.text(.27, .02, "Light branches are not used in the mask shown.", ha="center", fontsize=9.1, color=MUTED)
ax.text(.765, .02, "Both teal leaves get 100/200 = ½.", ha="center", fontsize=9.6, color=TEAL, weight="bold")
emit(fig, "70_treeshap_branches")

fig = new_figure()
ax = fig.add_axes([.11, .26, .85, .65])
heights = [v[0], v[0]+tree_share[0], v[-1], v[-1]]
starts = [0, v[0], heights[1], 0]
labels = [f"{v[0]:g}%", f"+{tree_share[0]:g} pp", f"+{tree_share[1]:g} pp", f"{v[-1]:g}%"]
for i, (start, high, color, lab) in enumerate(zip(starts, heights, [MUTED, TEAL, TEAL, RUST], labels)):
    raked_bar(ax, i, start, high, color, lab, high+.15)
    if i < 3:
        ax.hlines(high, i+.24, i+.76, colors=MUTED, linestyles="--", linewidth=1.25)
ax.set(xticks=range(4), xticklabels=["Training-path\nreference", "Utilization", "Past late", "R04\nscore"],
       ylabel="Predicted default risk (%)", ylim=(0, 10), xlim=(-.48, 3.48), yticks=range(0, 11, 2))
ax.grid(axis="y")
emit(fig, "71_treeshap_waterfall")
results["TreeSHAP"] = {"scores_none_use_late_both_pct": v.tolist(),
                      "base_pct": float(v[0]), "contributions_pp": tree_share.tolist(), "score_pct": float(v[-1]),
                      "matched_kernelshap_mask_scores_pct": matched_masks.tolist(),
                      "matched_kernelshap_contributions_pp": [float(matched_weighted_fit), float(v[-1]-v[0]-matched_weighted_fit)]}
print(results["TreeSHAP"])

# %% 03 — LIME: fit a weighted line and test what it misses (slides 74–75)
# > We hold the late flag at 1 and probe a related loan at 60% utilization because the fitted tree jumps there. This is not R04’s 70% utilization. A proximity weight selects what the surrogate should imitate.
# > This one-feature continuous demonstration uses weighted least squares and no feature-selection penalty. Residuals are against the tree, not default labels. 58% and 62% were not used to fit the line.
u0, sigma = 60.0, 3.0
queries = np.array([55, 59, 60, 65], dtype=float)
r = np.array([score(u, 1) for u in queries])
w = np.exp(-0.5*((queries-u0)/sigma)**2)
matrix = np.column_stack([np.ones(len(queries)), queries-u0])
coef = np.linalg.lstsq(matrix*np.sqrt(w[:, None]), r*np.sqrt(w), rcond=None)[0]
u_check = np.array([58, 62])
truth = np.array([score(u, 1) for u in u_check])


def g(u):
    return coef[0]+coef[1]*(np.asarray(u)-u0)


err = g(u_check)-truth
rmse = np.sqrt(np.mean(err**2))
assert np.allclose(coef, [5.8118246, .66303582], atol=1e-7)
assert np.isclose(rmse, 1.2147, atol=.001)

fig = new_figure(figsize=(7.8, 3.12))
ax = fig.add_axes([.11, .22, .84, .70])
x = np.linspace(53, 67, 241)
ax.plot(x, np.exp(-0.5*((x-u0)/sigma)**2), c=TEAL, lw=2.2, alpha=.72)
ax.vlines(queries, 0, w, colors=TEAL, lw=1.25, alpha=.7)
ax.scatter(queries, w, s=90, c=[TEAL, TEAL, RUST, TEAL], edgecolors=WHITE, lw=1.25, zorder=4)
for xp, wy, textxy in zip(queries, w, [(55, .315), (57.9, 1.04), (61.17, 1.065), (65, .315)]):
    ax.annotate(f"{wy:.3f}", (xp, wy), xytext=textxy, ha="center", va="bottom", fontsize=10.7,
                arrowprops=dict(arrowstyle="-", color=MUTED, lw=.9, shrinkB=6) if xp in (59, 60) else None)
ax.set(xlim=(53, 67), ylim=(0, 1.22), xlabel="Queried utilization (%)",
       ylabel="Weight in fit", xticks=[55, 59, 60, 65], yticks=[0, .25, .50, .75, 1])
ax.get_xticklabels()[1].set_ha("right")
ax.get_xticklabels()[2].set_ha("left")
ax.grid(axis="y")
emit(fig, "74_lime_proximity_weights")

fig = new_figure()
ax = fig.add_axes([.105, .229, .844, .62])
ax.step([54, 60, 66], [3, 8, 8], where="post", label="Original tree", color=TEAL, lw=2.55)
xx = np.linspace(54, 66, 100)
ax.plot(xx, g(xx), color=RUST, lw=2.3, label="Weighted straight line")
ax.scatter(queries, r, s=24+55*w, color=TEAL, ec=WHITE, lw=1.1, zorder=6)
for j, (u, orig, sur) in enumerate(zip(u_check, truth, g(u_check))):
    ax.vlines(u, min(orig, sur), max(orig, sur), colors=INK, linestyles="--", lw=1.6)
    ax.scatter([u], [orig], s=55, facecolors=PAPER, edgecolors=INK, lw=1.2, zorder=6)
    ax.text(u+(.16 if j == 0 else .17), .54*orig+.46*sur, f"{sur-orig:+.2f} pp",
            va="center", ha="left", fontsize=10.0, weight="bold",
            bbox=dict(boxstyle="round,pad=.19", ec="none", fc=PAPER))
ax.set(xlim=(54, 66), ylim=(1, 10), xlabel="Queried utilization (%) with past late fixed",
       ylabel="Predicted default risk (%)", xticks=[55, 58, 60, 62, 65], yticks=[2, 4, 6, 8, 10])
ax.legend(loc="lower center", bbox_to_anchor=(.50, 1.04), ncol=2, frameon=False, fontsize=10.3)
ax.grid(axis="y")
emit(fig, "75_lime_fit_and_residuals")
results["LIME"] = {"center_utilization_pct": u0, "bandwidth_pp": sigma, "queries_pct": queries.tolist(),
                   "weights": w.tolist(), "tree_scores_pct": r.tolist(), "surrogate_coefficients": coef.tolist(),
                   "holdout_utilizations_pct": u_check.tolist(), "holdout_tree_pct": truth.tolist(),
                   "holdout_surrogate_pct": g(u_check).tolist(), "residuals_pp": err.tolist(), "rmse_pp": float(rmse)}
print(results["LIME"])

# %% 04 — ALE: compare edges only for loans in their own bins (slides 80–81)
# > Accumulated local effects (ALE) are a plot of a feature across a sample, not a division of one prediction. Each borrower is scored twice at the edges of its observed utilization bin; keep its actual past-late flag.
# > Then take the mean change in each bin, add the means left to right, and subtract the count-weighted average. The zero line represents average accumulated effect, not zero default risk.
loans = np.array([[20, 0], [45, 1], [65, 0], [70, 1]])
edges = np.array([20, 55, 67, 80])
bins = np.clip(np.searchsorted(edges, loans[:, 0], side="right")-1, 0, len(edges)-2)
row_scores = np.array([[score(edges[k], late), score(edges[k+1], late)]
                       for (u, late), k in zip(loans, bins)])
row_moves = np.diff(row_scores, axis=1).ravel()
counts = np.bincount(bins)
deltas = np.array([row_moves[bins==b].mean() for b in range(len(counts))])
running = np.cumsum(deltas)
centre = np.average(running, weights=counts)
effects = running-centre
assert np.allclose(effects, [-1, 1, 1])
assert np.isclose(np.average(effects, weights=counts), 0)

fig = new_figure(figsize=(7.8, 3.17))
ax = fig.add_axes([.06, .20, .88, .70])
ax.spines[["left"]].set_visible(False)
ax.set(xlim=(19.4, 80.6), ylim=(0, 1.02), yticks=[], xticks=edges,
       xlabel="Utilization (%)")
for j in range(len(counts)):
    l, h = edges[j:j+2]
    ax.axvspan(l, h, facecolor=MINT if j==1 else WHITE, alpha=.98)
    ax.text((l+h)/2, .92, f"Bin {j+1}  ·  n = {counts[j]}", ha="center", va="center",
            fontsize=10.0, color=TEAL if j==1 else MUTED, weight="bold")
for e in edges:
    ax.axvline(e, color=LINE, lw=1.05, zorder=1)
for index, ((u, late), j, sc) in enumerate(zip(loans, bins, row_scores)):
    yy = [.65, .34, .57, .57][index]
    left_, right_ = edges[j:j+2]
    colour = TEAL if j==1 else MUTED
    ax.annotate("", (right_-.35, yy), (left_+.34, yy),
                arrowprops=dict(arrowstyle="-|>", lw=1.7 if j==1 else 1.0, color=colour))
    ax.scatter(u, yy, c=colour, s=36, zorder=5, ec=WHITE, linewidths=1)
    ax.text((left_+right_)/2, yy+.085, f"R0{index+1}: {sc[0]:g}% → {sc[1]:g}%",
            ha="center", va="bottom", color=colour, weight="bold" if j==1 else "normal", fontsize=10)
for j in range(len(counts)):
    ax.text(np.mean(edges[j:j+2]), .12, f"Mean: {deltas[j]:+g} pp" if deltas[j] else "Mean: 0 pp",
            ha="center", va="center", color=TEAL if j==1 else MUTED, fontsize=10.3, weight="bold")
emit(fig, "80_ale_loans_and_edges")

fig = new_figure()
ax = fig.add_axes([.11, .23, .83, .64])
ax.axhline(0, color=MUTED, lw=1.25, linestyle="--")
ax.stairs(running, edges, baseline=None, color=MUTED, lw=2.1, ls="--", label="Running sum")
ax.stairs(effects, edges, baseline=None, color=TEAL, lw=3, label="Centered ALE")
mids = (edges[:-1]+edges[1:])/2
ax.scatter(mids, effects, color=TEAL, s=46, zorder=4, ec=WHITE)
for m_, y_ in zip(mids, effects):
    ax.text(m_, y_-.23 if y_<0 else y_+.18, f"{y_:+g} pp", ha="center",
            va="top" if y_<0 else "bottom", color=TEAL, weight="bold", fontsize=10.3)
ax.set(xlim=(20, 80), ylim=(-1.70, 2.55), xticks=edges, yticks=[-1, 0, 1, 2],
       xlabel="Utilization (%)", ylabel="Accumulated effect (pp)")
ax.legend(loc="lower center", bbox_to_anchor=(.5, 1.06), ncol=2, frameon=False, fontsize=10.5)
ax.grid(axis="y")
emit(fig, "81_ale_accumulated_and_centered")
results["ALE"] = {"utilization_edges_pct": edges.tolist(), "edge_scores_pct": row_scores.tolist(),
                  "row_moves_pp": row_moves.tolist(), "counts": counts.tolist(), "bin_mean_moves_pp": deltas.tolist(),
                  "running_sum_pp": running.tolist(), "center_pp": float(centre), "centered_ale_pp": effects.tolist()}
print(results["ALE"])

# %% 05 — Integrated Gradients: area along a baseline path (slides 83–84)
# > The network computes r = 2 + 6 max(0, x1 + x2 - 1). The straight path from (0,0) to (1,1) places both inputs at alpha. It activates the unit after alpha = 1/2.
# > Keep a partial derivative distinct from the total path slope. Once the unit is on, one partial is 6 pp per input unit; moving both coordinates increases the score by 12 pp per unit of path progress.
def net(x):
    return 2+6*np.maximum(0, np.sum(x, axis=-1)-1)


def partials(x):
    return 6*(np.sum(x, axis=-1, keepdims=True)>1)*np.ones_like(x)


def path(alpha):
    return baseline+np.asarray(alpha)[..., None]*(target-baseline)


alpha = np.linspace(0, 1, 201)
alphamid = (np.arange(1000)+.5)/1000
area_estimate = partials(path(alphamid)).mean(axis=0)
integrated = (target-baseline)*area_estimate
assert np.allclose(integrated, [3, 3])
assert np.isclose(integrated.sum(), net(target)-net(baseline))

fig = new_figure(figsize=(7.8, 3.25))
left_ax = fig.add_axes([.095, .208, .364, .65])
left_ax.fill_between([0, 1], [1, 0], 1, color=MINT)
left_ax.plot([0, 1], [1, 0], ls="--", c=MUTED, lw=1.2)
left_ax.plot([0, .5], [0, .5], c=MUTED, lw=2.2)
left_ax.plot([.5, 1], [.5, 1], c=TEAL, lw=2.6)
left_ax.scatter([0, .5, 1], [0, .5, 1], s=48, c=[MUTED, RUST, TEAL], zorder=4, ec=WHITE)
left_ax.text(.06, .22, "Baseline", color=MUTED, fontsize=10.3)
left_ax.text(.72, .92, "R04", color=TEAL, fontsize=10.7, weight="bold")
left_ax.text(.535, .398, "Kink", color=RUST, fontsize=10.5, weight="bold")
left_ax.set(xlim=(-.06, 1.06), ylim=(-.06, 1.12), xlabel="High-use input",
            ylabel="Past-late input", xticks=[0, .5, 1], yticks=[0, .5, 1])
left_ax.set_title("Input path", pad=10, fontsize=11.7, weight="bold")

right_ax = fig.add_axes([.608, .208, .344, .65])
right_ax.plot(alpha, net(path(alpha)), color=TEAL, lw=2.6)
right_ax.axvline(.5, c=RUST, ls="--", lw=1.4)
right_ax.scatter([0, .5, 1], [net(baseline), net(path(.5)), net(target)],
                 s=48, c=[MUTED, RUST, TEAL], ec=WHITE, zorder=5)
right_ax.set(xlim=(-.045, 1.045), ylim=(1.35, 8.65), xticks=[0, .5, 1], yticks=[2, 4, 6, 8],
             xlabel="Path progress (α)", ylabel="Network PD (%)")
right_ax.grid(axis="y")
right_ax.set_title("Network score along the path", pad=10, fontsize=11.4, weight="bold")
emit(fig, "83_ig_input_path_and_score")

fig = new_figure()
ax = fig.add_axes([.13, .22, .825, .69])
ax.add_patch(Rectangle((.5, 0), .5, 6, color=MINT, ec=None, zorder=1))
ax.plot([0, .5], [0, 0], color=MUTED, lw=2.6, zorder=4)
ax.plot([.5, 1], [6, 6], color=TEAL, lw=2.75, zorder=4)
ax.vlines(.5, 0, 6, colors=RUST, linestyle="--", lw=1.45)
ax.scatter([.5, .5], [0, 6], s=58, facecolors=PAPER, edgecolors=RUST, zorder=6)
ax.text(.755, 3.0, "Area for each input\n½ × 6 = 3", ha="center", va="center", fontsize=12.0, weight="bold", color=TEAL)
ax.text(.23, .78, "Unit off", ha="center", fontsize=11.4, color=MUTED)
ax.text(.755, 6.38, "Same partial for both inputs", ha="center", fontsize=10.2, color=TEAL)
ax.set(xlim=(0, 1), ylim=(-.55, 7.25), xlabel="Path progress (α)",
       ylabel="Partial derivative\n(pp per input unit)", xticks=[0, .25, .5, .75, 1], yticks=[0, 3, 6])
ax.grid(axis="y")
emit(fig, "84_ig_partials_and_area")
results["Integrated Gradients"] = {"baseline_score_pct": float(net(baseline)), "target_score_pct": float(net(target)),
                                  "change_in_each_input": (target-baseline).tolist(), "kink_alpha": .5,
                                  "midpoint_steps": len(alphamid), "integral_pp_per_input_unit": area_estimate.tolist(),
                                  "contributions_pp": integrated.tolist()}
results["versions"] = {"numpy": np.__version__, "matplotlib": matplotlib.__version__}
assert len(rendered) == 10
if globals().get("WRITE_FIGURES", True):
    (output_dir/"worked_numbers.json").write_text(json.dumps(results, indent=2, allow_nan=False)+"\n",
                                                  encoding="utf-8")
print(results["Integrated Gradients"])
print(f"Verified five worked examples; generated {len(rendered)} figures.")
