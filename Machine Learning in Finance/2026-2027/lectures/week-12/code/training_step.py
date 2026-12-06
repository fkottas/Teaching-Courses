"""Numerical checkpoints for Week 12. This file needs only NumPy and SciPy."""
from __future__ import annotations

import json
from pathlib import Path

import numpy as np
from scipy.special import expit

NAMES = ("w11", "w12", "w21", "w22", "b1", "b2", "v1", "v2", "c")
THETA = np.array([1., -1., .50, 1., -.10, -.20, 1.20, -.70, -1.])
X = np.array([.60, .30])
Y = 1.
RATE = .10


def forward(theta, x=X, y=Y):
    """Keep local results needed for the backward pass. Loss uses a stable logit form."""
    w, b, v, c = theta[:4].reshape(2, 2), theta[4:6], theta[6:8], theta[8]
    z = w @ x + b
    h = np.maximum(0., z)
    s = v @ h + c
    p = expit(s)
    loss = np.logaddexp(0., s) - y*s
    return {"z": z, "h": h, "s": s, "p": p, "loss": loss}


def backward(theta, x, y, cache):
    """Differentiate the scalar loss, letting old weights carry the gradients backward."""
    d_score = cache["p"] - y
    d_hidden = d_score*theta[6:8]*(cache["z"] > 0)
    grad = np.r_[np.outer(d_hidden, x).ravel(), d_hidden, d_score*cache["h"], d_score]
    return d_score, d_hidden, grad


def numerical_gradient(theta, x=X, y=Y, eps=1e-5):
    """Change one parameter at a time while all other parameters stay fixed."""
    changes = np.eye(theta.size)*eps
    return np.array([(
        forward(theta+d, x, y)["loss"] - forward(theta-d, x, y)["loss"]
    )/(2*eps) for d in changes])


def bias_trial(delta, y=Y):
    trial = THETA.copy()
    trial[-1] += delta
    score = forward(trial, y=y)
    return dict(c=trial[-1], **score)


def make_evidence():
    old = forward(THETA)
    ds, dz, gradient = backward(THETA, X, Y, old)
    numeric = numerical_gradient(THETA)
    np.testing.assert_allclose(gradient, numeric, atol=1e-9, rtol=0.)
    change = -RATE*gradient
    updated = THETA + change
    new = forward(updated)
    assert new["loss"] < old["loss"]
    steps = [.1, .01, .001]
    slopes = [[eps, (bias_trial(eps)["loss"] - old["loss"])/eps,
              (bias_trial(eps)["loss"]-bias_trial(-eps)["loss"])/(2*eps)]
              for eps in steps]
    bump = THETA.copy()
    bump[0] += .01
    edge_only = forward(bump)
    eps = 1e-4
    edge_steps = np.eye(THETA.size)[0]*eps
    inactive_x = np.array([.10,.60])
    inactive = forward(THETA, inactive_x, 1.)
    inactive_d, inactive_delta, inactive_g = backward(THETA, inactive_x, 1., inactive)
    assert inactive_delta[0] == 0 and inactive_g[0] == 0
    derivative = old["p"]*(1-old["p"])
    neglog_slope = -1./old["p"]
    np.testing.assert_allclose(derivative*neglog_slope, ds, rtol=1e-12)
    return {
        "names":NAMES, "x":X, "y":Y, "theta":THETA, "rate":RATE,
        "old":old, "ds":ds, "dz":dz, "gradient":gradient, "change":change, "new_theta":updated, "new":new,
        "sigmoid_slope":derivative, "dp":neglog_slope, "number_check":numeric,
        "grad_error":np.max(np.abs(gradient-numeric)),
        "bias_trials":[bias_trial(d) for d in [-.10,0.,.10]], "bias_only":bias_trial(-RATE*ds),
        "slopes":slopes, "nondefault_old":bias_trial(0.,0.), "nondefault_step":bias_trial(-RATE*old["p"], 0.),
        "nondefault_trials":[bias_trial(d,0.) for d in [-.01,0.,.01]],
        "edge_bump":edge_only, "edge_diff":edge_only["loss"]-old["loss"],
        "edge_linear":.01*gradient[0], "edge_check_eps":eps,
        "edge_check":[forward(THETA-edge_steps)["loss"],forward(THETA+edge_steps)["loss"]],
        "inactive":{"forward":inactive,"ds":inactive_d,"dz":inactive_delta,"g":inactive_g},
        "second_p":.20, "second_loss":-np.log(.8), "batch_loss":(old["loss"]-np.log(.8))/2,
        "batch_dc":(ds+.20)/2, "batch_dc_change":-RATE*(ds+.20)/2,
        "quadratic":[[eta, 1+4*eta, (1+4*eta-3)**2] for eta in (.05,.25,.75,1.25)],
    }


def as_json(x):
    if isinstance(x,np.ndarray):
        return x.tolist()
    if isinstance(x,np.generic):
        return x.item()
    raise TypeError(type(x).__name__)


if __name__=="__main__":
    source=Path(__file__).resolve().parent
    payload=make_evidence()
    (source/"training_step_checkpoints.json").write_text(json.dumps(payload,default=as_json,indent=2)+"\n",encoding="utf-8")
    print(f"All 9 gradients verified. Loss {payload['old']['loss']:.8f} -> {payload['new']['loss']:.8f}.")
