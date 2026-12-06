"""Reproduce the hand calculation and the Week 12 synthetic credit benchmark."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np
import pandas as pd
from scipy.special import expit
from sklearn.ensemble import HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, log_loss, roc_auc_score

SEED = 202612
FEATURES = ["dti", "util", "bureau_z", "inq_6m", "emp_yrs"]
CHANNELS = ["utilization", "late_payment_flag", "payment_ratio"]
GAIN, LOSS, SLOTS = 1140., 5400., 200
MODEL_NAMES = ["Logistic, snapshot", "Boosting, snapshot", "MLP, snapshot",
               "Logistic, full history", "GRU, full history"]
ROOT = Path(__file__).resolve().parent


def bce(logits, y):
    """Mean binary cross-entropy, evaluated directly on logits."""
    return np.mean(np.logaddexp(0.0, logits) - y * logits)


def one_borrower(x=(.60, .30), y=1):
    """The nine parameters from both supplied packages, in a fixed order."""
    x = np.asarray(x, dtype=np.float64)
    theta = np.array([1., -1., .50, 1., -.10, -.20, 1.20, -.70, -1.])

    def forward(t):
        z = t[:4].reshape(2, 2) @ x + t[4:6]
        a = np.maximum(0, z)
        s = t[6:8] @ a + t[8]
        p = expit(s)
        return dict(z=z, a=a, s=s, p=p, loss=bce(s, y))

    before = forward(theta)
    ds = before["p"] - y
    dz = ds * theta[6:8] * (before["z"] > 0)
    gradient = np.r_[np.outer(dz, x).ravel(), dz, ds * before["a"], ds]
    delta = np.eye(9) * 1e-6
    finite = np.array([
        (forward(theta + d)["loss"] - forward(theta - d)["loss"]) / (2e-6)
        for d in delta
    ])
    after_theta = theta - .10 * gradient
    after = forward(after_theta)
    assert np.max(np.abs(finite - gradient)) < 1e-8
    return dict(x=x, y=y, before=before, after=after, theta=theta,
                new_theta=after_theta, derivative=ds, hidden_derivative=dz,
                gradient=gradient, finite_diff=finite,
                max_error=np.abs(finite - gradient).max(),
                double_sigmoid_loss=bce(before["p"], y))


def sequence_examples():
    history = np.array([.20, .35, .40, .40, .55, .80])
    filt = np.array([-.50, .20, .80])
    hits = np.lib.stride_tricks.sliding_window_view(history, 3) @ filt - .10
    scores = np.array([.80, 1.40, 2.10])
    values = np.array([.20, .70, .95])
    mask = np.array([0., 0., -np.inf])
    def normalize(x):
        y = np.exp(x - np.max(x))
        return y/y.sum()
    weights = normalize(scores + mask)
    unmasked = normalize(scores)
    assert weights[2] == 0 and np.isclose(weights.sum(), 1)
    return dict(util=history, kernel=filt, conv=hits, attention=weights,
                context=weights @ values, unmasked=unmasked,
                unmasked_context=unmasked @ values, gru=.35*.20+.65*.80)


def load(data_dir):
    """Use the archive's original row order to pair snapshot and history."""
    path = Path(data_dir)
    frame = pd.read_csv(path / "synthetic_credit_tabular.csv", dtype={"orig_month": str})
    seq = np.load(path / "synthetic_credit_sequences.npy", allow_pickle=False).astype(float)
    assert len(frame) == 4800 and seq.shape == (4800, 6, 3) and frame.app_id.is_unique
    assert np.isfinite(seq).all() and set(np.unique(seq[:,:,1])) <= {0., 1.}
    assert set(frame.default_12m.unique()) == {0, 1}
    masks = [frame.split.eq(k).to_numpy() for k in ("train", "val", "test")]
    assert np.all(np.stack(masks).sum(axis=0) == 1)
    assert [int(m.sum()) for m in masks] == [3200, 800, 800]
    date = frame.orig_month.to_numpy()
    assert date[masks[0]].max() < date[masks[1]].min() < date[masks[2]].min()
    assert date[masks[1]].max() < date[masks[2]].min()
    raw = frame[FEATURES].to_numpy(dtype=float)
    assert np.isfinite(raw).all()
    tr = masks[0]
    fit_seqs = seq[tr].reshape(-1,3)
    scale = lambda a, ref: (a-ref.mean(axis=0)) / np.maximum(ref.std(axis=0),1e-8)
    X, H = scale(raw, raw[tr]), scale(seq, fit_seqs)
    y = frame.default_12m.to_numpy(dtype=float)
    return frame, raw, X, H, y, masks


class ShallowMLP:
    def __init__(self, d, h, rng):
        self.q = dict(W=rng.normal(size=(d,h))*np.sqrt(2/d), b=np.zeros(h),
                      v=rng.normal(size=h)/np.sqrt(h), b_out=np.zeros(1))

    def __call__(self, x, h=None, truth=None):
        q = self.q
        z = x @ q["W"] + q["b"]
        a = np.maximum(z,0)
        s = a @ q["v"] + q["b_out"]
        if truth is None:
            return s
        ds = (expit(s)-truth)/len(truth)
        da = (ds[:,None]*q["v"])*(z>0)
        return dict(W=x.T@da, b=da.sum(axis=0), v=a.T@ds, b_out=np.array([ds.sum()]))


class SmallGRU:
    """Reset-before variant. u is a write fraction, not PyTorch's keep fraction."""
    def __init__(self, d, c, width, rng):
        self.width = width
        self.q = dict(v=rng.normal(size=d+width)/np.sqrt(d+width), b_out=np.zeros(1))
        for k in ("u","r","c"):
            self.q["W"+k] = rng.normal(size=(c,width))*.25
            self.q["U"+k] = rng.normal(size=(width,width))*.20
            self.q["b"+k] = np.zeros(width)

    def __call__(self, x, seq, truth=None):
        q = self.q
        state = np.zeros((len(x),self.width))
        trail = []
        for t in range(seq.shape[1]):
            o, xt = state, seq[:,t,:]
            u = expit(xt@q["Wu"]+o@q["Uu"]+q["bu"])
            r = expit(xt@q["Wr"]+o@q["Ur"]+q["br"])
            c = np.tanh(xt@q["Wc"]+(r*o)@q["Uc"]+q["bc"])
            state = (1-u)*o+u*c
            if truth is not None:
                trail.append((xt,o,u,r,c))
        feat = np.column_stack((x,state))
        s = feat@q["v"]+q["b_out"]
        if truth is None:
            return s
        dl = (expit(s)-truth)/len(truth)
        grads = {k:np.zeros_like(v) for k,v in q.items()}
        grads["v"],grads["b_out"] = feat.T@dl, np.array([dl.sum()])
        dh = dl[:,None]*q["v"][-self.width:]
        for xt,o,u,r,c in reversed(trail):
            gu = dh*(c-o)*u*(1-u)
            gc = dh*u*(1-c*c)
            candidate_back = gc@q["Uc"].T
            gr = candidate_back*o*r*(1-r)
            for k,grad,hstate in [("u",gu,o),("r",gr,o),("c",gc,r*o)]:
                grads["W"+k] += xt.T@grad
                grads["U"+k] += hstate.T@grad
                grads["b"+k] += grad.sum(axis=0)
            dh = dh*(1-u) + candidate_back*r + gu@q["Uu"].T + gr@q["Ur"].T
        return grads


def train(model, X, H, y, masks, *, epochs=80, rate=.005, wd=.0005, seed=SEED, patience=10):
    """Adam updates on training mini-batches; restore best validation checkpoint."""
    tr,va,_ = masks
    rng = np.random.default_rng(seed)
    idx = np.flatnonzero(tr)
    q = model.q
    m,v = ({k:np.zeros_like(z) for k,z in q.items()} for _ in range(2))
    best_loss, chosen, best, step = np.inf, 0, None, 0
    history = []
    for ep in range(1,epochs+1):
        shuffled = rng.permutation(idx)
        for batch in np.array_split(shuffled, int(np.ceil(len(idx)/128))):
            grads = model(X[batch], H[batch], y[batch])
            step += 1
            for k, param in q.items():
                g = grads[k] + (wd * param if not k.startswith("b") else 0.)
                m[k] = .9*m[k]+.1*g
                v[k] = .999*v[k]+.001*g*g
                param -= rate * (m[k]/(1-.9**step))/(np.sqrt(v[k]/(1-.999**step))+1e-8)
        lt = float(bce(model(X[tr],H[tr]),y[tr]))
        lv = float(bce(model(X[va],H[va]),y[va]))
        history.append([ep,lt,lv])
        if lv < best_loss - 1e-6:
            best_loss, chosen, best = lv, ep, {k:v.copy() for k,v in q.items()}
        if ep-chosen >= patience:
            break
    if best is None:
        raise RuntimeError("No validation checkpoint was saved")
    model.q = best
    return dict(history=history, best=chosen, stopped=history[-1][0], validation_loss=best_loss)


def check_gru():
    """Check selected derivatives on a small three-step batch."""
    rng=np.random.default_rng(42)
    mod=SmallGRU(2,2,2,rng)
    x,h,y=rng.normal(size=(3,2)),rng.normal(size=(3,3,2)),np.array([1.,0.,1.])
    g=mod(x,h,y)
    gaps=[]
    for k,i in [("Wu",(0,0)),("Ur",(1,0)),("bc",(1,)),("Uc",(0,1)),("v",(2,))]:
        p=mod.q[k]
        z=p[i]
        p[i]=z+1e-6
        plus=bce(mod(x,h),y)
        p[i]=z-1e-6
        minus=bce(mod(x,h),y)
        p[i]=z
        gaps.append(abs((plus-minus)/2e-6 - g[k][i]))
    assert max(gaps)<1e-8
    return max(gaps)


def metric(probs, y, ids, k=SLOTS):
    pred = np.asarray(probs)
    assert np.isfinite(pred).all() and np.all((0 <= pred)&(pred <= 1))
    take=np.lexsort((ids,pred))[:k]
    defaults=int(y[take].sum())
    return dict(auc=roc_auc_score(y,pred), brier=brier_score_loss(y,pred),
                logloss=log_loss(y,pred,labels=[0,1]), observed=int(y.sum()),
                expected=float(pred.sum()), oe=float(y.sum()/pred.sum()),
                n=len(y), approved=len(take), defaults=defaults,
                value=float(len(take)*GAIN-defaults*(GAIN+LOSS)),
                expected_value=float((GAIN-pred[take]*(GAIN+LOSS)).sum()))


def paired_auc(y, a, b, months, seed=SEED, n_reps=600):
    """Paired case-level resampling within each of the two test months."""
    rng=np.random.default_rng(seed)
    blocks=[np.flatnonzero(months==k) for k in np.unique(months)]
    diffs=[]
    for _ in range(n_reps):
        sample=np.concatenate([rng.choice(c,len(c),replace=True) for c in blocks])
        diffs.append(roc_auc_score(y[sample],a[sample])-roc_auc_score(y[sample],b[sample]))
    return dict(delta=roc_auc_score(y,a)-roc_auc_score(y,b),
                interval=np.quantile(diffs,[.025,.975]), repeats=n_reps)


def run(data_dir, *, bootstrap=True):
    hand=one_borrower()
    dead=one_borrower((.10,.60))
    assert np.isclose(hand["before"]["p"],.261149993915751) and hand["after"]["loss"]<hand["before"]["loss"]
    assert dead["hidden_derivative"][0]==0. and dead["gradient"][6]==0.
    recurrent_check=check_gru()
    df, raw, X, H, y, masks = load(data_dir)
    tr,va,te=masks
    full=np.column_stack((X,H.reshape(len(H),-1)))
    tab=LogisticRegression(max_iter=1000).fit(X[tr],y[tr])
    boosted=HistGradientBoostingClassifier(max_iter=160,learning_rate=.05,max_leaf_nodes=15,
                                           min_samples_leaf=40,l2_regularization=1.,
                                           early_stopping=False,random_state=SEED).fit(raw[tr],y[tr])
    mlp=ShallowMLP(5,16,np.random.default_rng(SEED))
    mlp_state=train(mlp,X,H,y,masks,rate=.005,wd=.001)
    linear_history=LogisticRegression(max_iter=1000).fit(full[tr],y[tr])
    gru=SmallGRU(5,3,8,np.random.default_rng(SEED))
    gru_state=train(gru,X,H,y,masks,rate=.007,wd=.001,epochs=80)
    preds=[tab.predict_proba(X[te])[:,1],boosted.predict_proba(raw[te])[:,1],
           expit(mlp(X[te])),linear_history.predict_proba(full[te])[:,1],expit(gru(X[te],H[te]))]
    ids=df.app_id.to_numpy()[te]
    months=df.orig_month.to_numpy()[te]
    yt=y[te]
    evidence=dict(
        seed=SEED, hand=hand, inactive=dead, sequence=sequence_examples(), reccheck=recurrent_check,
        metrics={n:metric(p,yt,ids) for n,p in zip(MODEL_NAMES,preds)},
        training={"MLP":mlp_state,"GRU":gru_state},
        splits=[dict(rows=int(k.sum()), defaults=int(y[k].sum()),
                     first=df.orig_month[k].min(),last=df.orig_month[k].max()) for k in masks],
    )
    if bootstrap:
        evidence["paired"]={"MLP minus logistic":paired_auc(yt,preds[2],preds[0],months),
                             "GRU minus logistic history":paired_auc(yt,preds[4],preds[3],months)}
    return evidence


def serial(x):
    if isinstance(x,np.ndarray):
        return x.tolist()
    if isinstance(x,np.generic):
        return x.item()
    raise TypeError(type(x).__name__)


if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=ROOT/"data")
    parser.add_argument("--out",type=Path,default=ROOT/"results.json")
    args=parser.parse_args()
    report=run(args.data)
    args.out.write_text(json.dumps(report,default=serial,indent=2,allow_nan=False)+"\n",encoding="utf-8")
    print(pd.DataFrame(report["metrics"]).T[["auc","brier","oe","approved","defaults","value"]].round(5).to_string())
    print({k:(v["best"],v["stopped"]) for k,v in report["training"].items()})
