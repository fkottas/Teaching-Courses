#!/usr/bin/env python3
"""Reproduce the synthetic credit-model validation case used in Lecture 11."""
from pathlib import Path
import argparse
import json
import math
import numpy as np
import pandas as pd
from scipy.optimize import brentq
from scipy.special import expit, logit
from scipy.stats import chi2
from sklearn.isotonic import IsotonicRegression
from sklearn.metrics import roc_auc_score, log_loss


WEEK_DIR = Path(__file__).resolve().parents[1]
EPS = 1e-8
COLS = ["app_id","orig_month","channel","region","dti","util","bureau_z","inq_6m",
        "emp_yrs","logit_v21","pd_v21","ev_eur","approved","mob_asof_2026_04",
        "mob_asof_2026_07","mature_12m_jul26","default_12m_obs","dpd30_mob3_obs"]

def clip(x):
    return np.clip(x,EPS,1-EPS)

def xmatrix(z):
    return np.column_stack([np.ones(len(z)),z])

def fit_logistic(z,y):
    """Unpenalized two-parameter recalibration; Newton steps on log loss."""
    x=xmatrix(z)
    beta=np.array([0.,1.])
    for _ in range(50):
        q=expit(x@beta)
        mat=x.T@((q*(1-q))[:,None]*x)
        step=np.linalg.solve(mat,x.T@(y-q))
        beta+=step
        if np.max(np.abs(step))<=1e-10:
            break
    q=expit(x@beta)
    assert np.max(np.abs(x.T@(y-q)))<1e-7
    cov=np.linalg.inv(x.T@((q*(1-q))[:,None]*x))
    return beta,np.sqrt(np.diag(cov))

def pois(o,e):
    """Garwood exact Poisson interval, conditional on fixed E."""
    low=0.0 if o==0 else .5*chi2.ppf(.025,2*o)/e
    return [low,.5*chi2.ppf(.975,2*(o+1))/e]

def wilson(o,n):
    z=1.959963984540054
    r=o/n
    c=(r+z*z/(2*n))/(1+z*z/n)
    s=z/(1+z*z/n)*math.sqrt(r*(1-r)/n+z*z/(4*n*n))
    return [c-s,c+s]

def stats(q,y):
    o,e,n=int(y.sum()),float(q.sum()),len(y)
    return {"n":n,"o":o,"e":e,"obs":o/n,"pred":e/n,"oe":o/e,"oe_ci":pois(o,e),
            "wilson":wilson(o,n),"auc":float(roc_auc_score(y,q)),
            "brier":float(np.mean((y-q)**2)),"ll":float(log_loss(y,clip(q)))}

def bandstats(q,y,q_anchor,edges):
    idx=np.searchsorted(edges[1:-1],q_anchor,side="right")
    all=[]
    for i,(l,h) in enumerate(zip(edges[:-1],edges[1:])):
        is_bin=idx==i
        n=int(np.sum(is_bin))
        if n==0:
            continue
        b=y[is_bin]; p=q[is_bin]; o=int(b.sum())
        all.append({"lo":l,"hi":h,"n":n,"o":o,"e":float(p.sum()),"obs":o/n,
                    "pred":float(p.mean()),"ci":wilson(o,n)})
    return all

def distributions(ref,current,edges):
    a=np.histogram(ref,bins=edges)[0].astype(int)
    b=np.histogram(current,bins=edges)[0].astype(int)
    r=(a+.5)/(a.sum()+.5*len(a)); s=(b+.5)/(b.sum()+.5*len(b))
    terms=(s-r)*np.log(s/r)
    return {"ref_n":a,"live_n":b,"ref":r,"live":s,"terms":terms,"total":float(terms.sum())}

def point(d,q,y):
    h=expit(q)
    return stats(h,y)

def block(d):
    return d.pd_v21.to_numpy(),d.default_12m_obs.to_numpy()

def clean(data):
    d=pd.read_csv(data,usecols=COLS)
    assert len(d)==16000 and d.app_id.nunique()==16000
    assert list(d.groupby("orig_month").size().unique())==[1000]
    z=-3.10+2.40*d.dti+1.35*d.util-.95*d.bureau_z+.22*d.inq_6m-.06*d.emp_yrs
    np.testing.assert_allclose(z,d.logit_v21,atol=1e-10)
    np.testing.assert_allclose(expit(z),d.pd_v21,atol=1e-12)
    np.testing.assert_allclose(1140-(1140+5400)*d.pd_v21,d.ev_eur,atol=1e-8)
    # "Approved" denotes booked in this teaching dataset.
    accepted=((d["approved"]==1) & (d["mature_12m_jul26"]==1))
    assert accepted.equals(d.default_12m_obs.notna())
    return d

def run(data):
    d=clean(data)
    matured=d.loc[d.default_12m_obs.notna()].copy()
    a=matured[matured.orig_month.isin(["2025-01","2025-02","2025-03"])]
    recent=matured[matured.orig_month.between("2025-04","2025-07")]
    fit=matured[matured.orig_month.isin(["2025-04","2025-05"])]
    dev=matured[matured.orig_month=="2025-06"]
    test=matured[matured.orig_month=="2025-07"]
    assert [len(x) for x in [a,recent,matured,fit,dev,test]]==[1369,1783,3152,875,425,483]
    p_fit,y_fit=block(fit)
    p_test,y_test=block(test)
    z_fit=logit(p_fit)
    beta,se=fit_logistic(z_fit,y_fit)
    alpha=brentq(lambda a:float((expit(z_fit+a)-y_fit).sum()),-5,5)
    iso=IsotonicRegression(increasing=True,out_of_bounds="clip").fit(z_fit,y_fit)
    names=["Frozen PD","Intercept only","Logistic map","Isotonic"]
    def maps(p):
        z=logit(clip(p))
        return [p,expit(z+alpha),expit(beta[0]+beta[1]*z),clip(iso.predict(z))]
    split={}
    effects={}
    for n,g in [("fit",fit),("select",dev),("test",test)]:
        p,y=block(g)
        qs=maps(p)
        split[n]={k:stats(q,y) for k,q in zip(names,qs)}
    winner=min(names,key=lambda m:split["select"][m]["ll"])
    widx=names.index(winner)
    bw,sw=fit_logistic(logit(p_test),y_test)
    sr,se_r=fit_logistic(logit(recent.pd_v21.to_numpy()),recent.default_12m_obs.to_numpy())
    oracle=brentq(lambda a:float(expit(logit(recent.pd_v21.to_numpy())+a).sum()-recent.default_12m_obs.sum()),-5,5)
    q_best=maps(p_test)[widx]
    # One held-out vintage: paired resampling of applications, conditional on July.
    rng=np.random.default_rng(202611)
    sel=rng.integers(0,len(test),(3000,len(test)))
    loss_delta=(y_test-q_best)**2-(y_test-p_test)**2
    ll=lambda x:-(y_test*np.log(clip(x))+(1-y_test)*np.log1p(-clip(x)))
    lld=ll(q_best)-ll(p_test)
    def paired(x):
        return [float(x.mean()),*np.quantile(x[sel].mean(axis=1),[.025,.975]).tolist()]
    # A sensitivity distribution is deliberately computed from a fixed pre-alert
    # reference, not the unknown binning of the supplied monthly summary.
    edges=[0,.20,.30,.40,.50,.60,1.]
    baseline=d.loc[d.orig_month<="2025-10","dti"]
    monthly=[]
    for month,g in d.groupby("orig_month",sort=True):
        mt=matured[matured.orig_month==month]
        # April snapshot is used consistently for early DPD (October onward only).
        d3=g.loc[(g.mob_asof_2026_04>=3)&(g.approved==1),"dpd30_mob3_obs"].dropna()
        monthly.append({"month":month,"app":len(g),"booked":int(g.approved.sum()),
            "approval":float(g.approved.mean()),"dti":float(g.dti.mean()),
            "pd_all":float(g.pd_v21.mean()),"mob_apr":int(g.mob_asof_2026_04.iloc[0]),
            "mob_jul":int(g.mob_asof_2026_07.iloc[0]),
            "psi":distributions(baseline,g.dti,edges)["total"],
            "dpd_n":len(d3),"dpd_o":int(d3.sum()),"dpd":float(d3.mean()) if len(d3) else None,
            "outcome":stats(*block(mt)) if len(mt) else None})
    feb=d.loc[d.orig_month=="2026-02","dti"]
    group=[]
    for var in ["channel","region"]:
        for g,rows in recent.groupby(var):
            group.append({"var":var,"group":g,**stats(*block(rows))})
    risk=[a["oe"] for a in group]
    qgrid=np.linspace(.003,.22,31)
    evaluate=[x.tolist() for x in maps(qgrid)]
    rel_edges=[0,.03,.06,.09,.121]
    rel_recent=bandstats(*block(recent),recent.pd_v21.to_numpy(),rel_edges)
    rel_test=[bandstats(q,y_test,p_test,rel_edges) for q in maps(p_test)]
    july=d[d.orig_month=="2025-07"].sort_values("app_id").copy()
    proposal=july.pd_v21.to_numpy(float)
    g,l=1140.,5400.
    pgrid=[1,1.15,1.30,1.45,1.60]
    lgds=[.45,.50,.55,.60,.65]
    # Same approved July 2025 loans; stress changes PD and LGD only.
    stress=[[float(np.sum((1-np.minimum(k*p_test,1))*g-np.minimum(k*p_test,1)*12000*lgd))
             for lgd in lgds] for k in pgrid]
    np.testing.assert_allclose(stress[0][0],347162.25,atol=.02)
    np.testing.assert_allclose(stress[-1][-1],105626.16,atol=.02)
    # Selection is judged using predictions on all applicants. Actual outcomes
    # are available under the historical policy only, not for unbooked cases.
    def decision(pd_,cap,nn=600):
        scored=july.assign(_pd=pd_, _v=g-(g+l)*pd_)
        keep=scored[scored._pd<=cap].sort_values(["_v","app_id"],ascending=[False,True]).head(nn)
        n=len(keep)
        return {"n":n,"v":float(keep._v.sum()),"known":int(keep.default_12m_obs.notna().sum()),
                "o_known":int(keep.default_12m_obs.sum()),"e":float(keep._pd.sum()),
                "worst":float(keep._pd.max()) if n else None,"ids":set(keep.app_id)}
    policy_map=maps(proposal)
    grid=[.07,.08,.09,.10,.11,.12,.13,.14,.15,.17,.20]
    policies={name:[] for name in names}
    for name,p in zip(names,policy_map):
        for cap in grid:
            q=decision(p,cap)
            policies[name].append({"cap":cap,**{k:v for k,v in q.items() if k!="ids"}})
    old=decision(proposal,.12)
    picked=decision(policy_map[widx],.12)
    assert old["ids"]==set(test.app_id)
    common_old=july[july.app_id.isin(old["ids"] & picked["ids"])]
    severe_pd=np.minimum(1.6*p_test,1)
    severe_value=(1-severe_pd)*g-severe_pd*7800
    cohort_labels=["Jan 25","Apr 25","Jul 25","Oct 25","Jan 26","Feb 26","Apr 26"]
    vintage_ix=[0,3,6,9,12,13,15]
    vintage=[{"label":name,"apr":monthly[i]["mob_apr"],"july":monthly[i]["mob_jul"],
              "n":monthly[i]["booked"]} for i,name in zip(vintage_ix,cohort_labels)]
    app_logit=np.array([-3.10,2.4*.34,1.35*.45,-.95*(-.10),.22,-.06*5.])
    zval=app_logit.sum()
    zprod=zval-.95*(.55-(-.10))
    case={}
    for name,z in [("validated",zval),("production",zprod)]:
        p=expit(z)
        case[name]={"z":z,"p":p,"v":g-(g+l)*p,"odds":p/(1-p)}
    case["terms"]=app_logit
    tiny_n,tiny_o,tiny_pd=38,3,.05
    small={"n":tiny_n,"o":tiny_o,"e":tiny_n*tiny_pd,"oe":tiny_o/(tiny_n*tiny_pd),
           "oe_ci":pois(tiny_o,tiny_n*tiny_pd),"wilson":wilson(tiny_o,tiny_n)}
    def plain(z):
        if isinstance(z,np.ndarray):return z.tolist()
        if isinstance(z,np.generic):return z.item()
        raise TypeError(type(z))
    counts={"app":len(d),"booked":int(d.approved.sum()),"mature":len(matured),
            "mature_time_all":int(d.mature_12m_jul26.sum()),"o":int(matured.default_12m_obs.sum())}
    # Values for the principal callouts are asserted against the original data.
    assert math.isclose(case["validated"]["p"],.1596,abs_tol=.0001)
    assert len(rel_recent)==4 and sum(b["n"] for b in rel_recent)==len(recent)
    assert recent.default_12m_obs.sum()==161 and abs(recent.pd_v21.sum()-116.88)<.01
    out={
        "case":case,"counts":counts,"monthly":monthly,"vintage":vintage,
        "early":stats(*block(a)),"recent":stats(*block(recent)),"pooled":stats(*block(matured)),
        "psi_feb":distributions(baseline,feb,edges),"psi_edges":edges,
        "names":names,"alpha":alpha,"beta":beta,"cal_se":se,
        "iso_knots":len(iso.X_thresholds_),
        "grid_p":qgrid,"grid_cal":evaluate,
        "fit":split["fit"],"select":split["select"],"test":split["test"],
        "choice":winner,"test_slope":[bw[0],bw[1],sw[0],sw[1]],
        "recent_slope":[sr[0],sr[1],se_r[0],se_r[1]],"recent_a_oracle":oracle,
        "test_pair_brier":paired(loss_delta),"test_pair_ll":paired(lld),
        "rel_recent":rel_recent,"rel_test":rel_test,"groups":group,
        "stress":stress,"lgds":lgds,"pd_mult":pgrid,
        "mean_pd_july":p_test.mean(),"sum_pd_july":p_test.sum(),
        "policy_grid":grid,"policies":policies,
        "replay":{"frozen_n":old["n"],"chosen_n":picked["n"],"overlap":len(old["ids"] & picked["ids"]),
                  "frozen_v":old["v"],"chosen_v":picked["v"],"chosen_known":picked["known"],
                  "frozen_o":old["o_known"],"chosen_o_known":picked["o_known"],
                  "common_frozen_v":float(common_old.ev_eur.sum()),
                  "severe_negative":int((severe_value<0).sum()),
                  "severe_ev_min":float(severe_value.min())},
        "tiny":small,"prob_example": {name:maps(np.array([.03,.08,.12,.18]))[j]
              for j,name in enumerate(names)}
    }
    return json.loads(json.dumps(out,default=plain,allow_nan=False))

if __name__=="__main__":
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--data",type=Path,default=WEEK_DIR/"data"/"credit_monitoring.csv.gz")
    parser.add_argument("--out",type=Path,default=Path.cwd()/"week11_worked_results.json")
    args=parser.parse_args()
    out=run(args.data)
    args.out.write_text(json.dumps(out,indent=2)+"\n",encoding="utf-8")
    print(f"Verified the case, {len(out['monthly'])} origination months and {out['test'][out['choice']]['n']} held-out loans.")
