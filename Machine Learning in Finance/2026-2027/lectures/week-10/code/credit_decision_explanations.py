# %% 01. The loan file at the moment of application (slides 2–5)
# > Start here. R04 is fictional. Balance and credit limit refer to an existing credit line. The decision concerns a new loan.
from itertools import permutations
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from IPython.display import display

root = Path.cwd()
outroot = root / "week10_outputs"
output = outroot / "figures"
output.mkdir(parents=True, exist_ok=True)
navy, teal, ochre, slate = "#192D42", "#176C60", "#A74A2E", "#526779"
plt.rcParams.update({"axes.spines.top": False, "axes.spines.right": False,
                     "font.size": 11, "axes.labelcolor": navy, "text.color": navy,
                     "axes.grid": True, "grid.alpha": .18, "figure.facecolor": "white"})

def publish(fig, stem):
    fig.tight_layout(pad=1.5)
    fig.savefig(output / f"{stem}.png", dpi=210, bbox_inches="tight")
    fig.savefig(output / f"{stem}.svg", bbox_inches="tight")
    display(fig)
    plt.close(fig)

def score(utilization, previous_late):
    """Return a probability on [0, 1]; 60 percent is included in the high band."""
    high = np.asarray(utilization) >= .60
    late = np.asarray(previous_late, dtype=int)
    return (.02 + .02 * high + .01 * late + .03 * high * late)

def route(p):
    return np.where(np.asarray(p) >= .07, "Manual review", "Ordinary checks")

balance, limit, late = 700, 1000, 1
r04_u = balance / limit
p04 = float(score(r04_u, late))
assert np.isclose(p04, .08) and route(p04) == "Manual review"
print(f"R04: €{balance}/€{limit} = {r04_u:.0%}; prior late = {late}.")
print(f"Fitted-rule output: {p04:.0%}. Illustrative policy route: {route(p04)}.")

# %% 02. Use the same rule for all four input profiles (slides 6–9)
# > The rule in this classroom is given, not estimated. When re-scoring a scenario, keep the same rule.
profiles = pd.DataFrame({
    "Profile": ["Low, no late", "High, no late", "Low, late", "High, late"],
    "Utilization": [.20, .70, .20, .70],
    "Prior late": [0, 0, 1, 1]})
profiles["Predicted PD (%)"] = 100 * score(profiles.Utilization, profiles["Prior late"])
np.testing.assert_allclose(profiles["Predicted PD (%)"], [2, 4, 3, 8])
display(profiles.round(2))
payment = np.array([0, 50, 100, 150, 200])
trial_util = (balance - payment) / limit
trial_pd = score(trial_util, late)
scenarios = pd.DataFrame({"Payment (€)":payment, "Utilization (%)":100*trial_util,
                         "PD (%)":100*trial_pd, "Policy route":route(trial_pd)})
assert payment[np.flatnonzero(trial_pd < .07)[0]] == 150
display(scenarios)

# %% 03. Explain one prediction with two reveal orders (slides 11–18)
# > The reference profile has 20% utilization and no prior late payment. The four scores are read in this fixed order: neither input revealed, utilization only, late flag only, both.
def allocate(v):
    base, only_u, only_l, final = np.asarray(v)
    edges = np.array([[only_u-base, final-only_l],
                      [final-only_u, only_l-base]])
    phi = edges.mean(axis=1)
    np.testing.assert_allclose(base + phi.sum(), final, atol=1e-14)
    return edges, phi

one = 100*score([.20,.70,.20,.70],[0,0,1,1])
edges, phi = allocate(one)
np.testing.assert_allclose(phi,[3.5,2.5])
display(pd.DataFrame({"Input":["Utilization","Prior late"],
                      "Utilization revealed first":edges[:,0],
                      "Prior late revealed first":edges[:,1],
                      "Average contribution (pp)":phi}))
print(f"Reconciliation: {one[0]:.1f}% + {phi[0]:.1f} pp + {phi[1]:.1f} pp = {one[-1]:.1f}%.")
fig, ax = plt.subplots(figsize=(8, 3.5))
starts=[0,one[0],one[0]+phi[0],0]
vals=[one[0],*phi,one[-1]]
ax.bar(range(4),vals,bottom=starts,width=.52,color=[navy,ochre,ochre,navy])
for i, (start, val) in enumerate(zip(starts, vals)):
    ax.text(i,start+val+.25,f"{val:g}%" if i in (0,3) else f"+{val:g} pp",ha="center",weight="bold")
    if i<3: ax.plot([i+.26,i+.74],[start+val,start+val],color=slate,linewidth=1)
ax.set(xticks=range(4),xticklabels=["Reference","Utilization","Prior late","R04"],
       ylabel="Predicted 12-month PD (%)",ylim=(0,9.5),title="What accounts for the gap from 2% to 8%?")
publish(fig,"01_r04_waterfall")

# %% 04. Change the reference without changing R04 (slides 19–22)
# > These four historical donor profiles are distinct from the audited loans. They are balanced on purpose. Unrevealed inputs come from each donor row; average the four predictions.
du, dl = np.array([.20,.45,.65,.70]),np.array([0,1,0,1])
donors = np.vstack([100*score(du,dl),100*score(r04_u,dl),
                    100*score(du,late),np.repeat(100*p04,4)])
shared = donors.mean(axis=1)
group_edges, group_phi = allocate(shared)
np.testing.assert_allclose(shared,[4.25,6,5.5,8])
np.testing.assert_allclose(group_phi,[2.125,1.625])
display(pd.DataFrame(np.column_stack([donors,shared]),
        columns=["D01","D02","D03","D04","Mean PD (%)"],
        index=["Neither","Utilization only","Prior late only","Both"]))
display(pd.DataFrame({"Reference":["D01 only","Four historical donors"],
   "Baseline PD (%)":[one[0],shared[0]],"Utilization (pp)":[phi[0],group_phi[0]],
   "Prior late (pp)":[phi[1],group_phi[1]],"R04 PD (%)":[one[-1],shared[-1]]}))

# %% 05. Observe what happened on four funded teaching loans (slides 24–26)
# > Later, after the 12-month window, the four funded teaching records have a label. R04 was funded after manual review. Its eventual outcome is used only in evaluation. Four rows teach arithmetic, not reliability.
ids = ["R01","R02","R03","R04"]
au, al, y = np.array([.20,.45,.65,.70]),np.array([0,1,0,1]),np.array([0,0,0,1])
p = score(au,al)
sq = (y-p)**2
b0 = float(np.mean(sq))
assert np.isclose(b0,.212325)
display(pd.DataFrame({"Loan":ids,"Utilization (%)":100*au,"Prior late":al,"Default observed":y,
                      "PD (%)":100*p,"Squared error":sq}).round(6))
print(f"Mean squared probability error (Brier loss): {b0:.6f}.")

# %% 06. Shuffle one column and re-score the same rows (slides 27–29)
# > Swap only the late flags of R03 and R04. Preserve the observed outcomes, the remaining input, the borrower order, and the scoring rule.
after_late = al[[0,1,3,2]]
p_swap = score(au,after_late)
sq_swap = (y-p_swap)**2
b_swap = float(np.mean(sq_swap))
assert np.isclose(b_swap-b0,.02)
display(pd.DataFrame({"Loan":ids,"Observed y":y,"Late before":al,"Late after":after_late,
                      "PD before (%)":100*p,"PD after (%)":100*p_swap,
                      "Error before":sq,"Error after":sq_swap}).round(6))
print(f"Added Brier loss: {b_swap:.6f} − {b0:.6f} = {b_swap-b0:.6f}.")

# %% 07. Repeat the shuffle and compare the two columns (slides 31–37)
# > Four row positions have 4 × 3 × 2 × 1 orders. Some orders produce identical columns because flags repeat. In larger studies sample many random orders on unseen records.
orders=np.array(list(permutations(range(4))))
def brier(p_hat): return float(np.mean((y-p_hat)**2))
d_u=np.array([brier(score(au[o],al))-b0 for o in orders])
d_l=np.array([brier(score(au,al[o]))-b0 for o in orders])
freq_val,freq_n=np.unique(d_l.round(9),return_counts=True)
display(pd.DataFrame({"Input":["Utilization","Prior late"],"Mean added Brier":[d_u.mean(),d_l.mean()],
                      "Smallest draw":[d_u.min(),d_l.min()],"Largest draw":[d_u.max(),d_l.max()]}).round(6))
display(pd.DataFrame({"Added Brier from a late-column shuffle":freq_val,"Orders":freq_n}))
fig, a=plt.subplots(figsize=(7.8,3.55))
a.bar(["Utilization","Past late payment"],[d_u.mean(),d_l.mean()],color=[teal,ochre],width=.48)
for i,x in enumerate([d_u.mean(),d_l.mean()]): a.text(i,x+.0004,f"+{x:.5f}",ha="center",weight="bold")
a.set(ylabel="Mean added Brier loss",ylim=(0,max(d_u.mean(),d_l.mean())*1.27),
      title="What does this scoring rule rely on in this audit?")
publish(fig,"02_permutation")

# %% 08. Draw one response, then the average (slides 45–50)
# > Vary utilization deliberately, with all other fields fixed for each row. This is different from shuffling. The plot is a step because the toy model uses a band.
grid=np.array([.20,.40,.50,.59,.60,.70,.80])
ice = 100*score(grid[None,:], al[:,None])
pdp = ice.mean(axis=0)
display(pd.DataFrame({"Trial utilization (%)":100*grid,"R04 ICE (%)":ice[3],
                      "R03 ICE (%)":ice[2],"Four-loan PDP (%)":pdp}))
fig,a=plt.subplots(figsize=(8,3.75))
for z,name,color,style in [(ice[3],"R04, prior late",ochre,"-"),
                            (ice[2],"R03, no prior late",teal,"-"),
                            (pdp,"Mean across four loans",navy,"--")]:
    a.step(100*grid,z,where="post",label=name,color=color,linestyle=style,linewidth=2)
a.axvline(60,color=slate,lw=.8,alpha=.6)
a.set(xlabel="Trial utilization (%)",ylabel="Predicted PD (%)",ylim=(0,9.5),
      title="At 60%, the two individual curves jump by different amounts")
a.legend(loc="upper left",frameon=False)
publish(fig,"03_ice_pdp")

# %% 09. Apply probabilities to contract payoffs (slides 52–60)
# > The threshold for referring a file to a person is different from the probability that makes expected value zero.
def expected_value(p, gain, loss):
    return (1-p)*gain-p*loss
pd_case=np.array([p04,p04,.03])
g, l=np.array([120.,120.,120.]),np.array([880.,1680.,880.])
weighted_gain=(1-pd_case)*g; weighted_loss=pd_case*l
vv=expected_value(pd_case,g,l)
np.testing.assert_allclose(vv,[40,-24,90])
display(pd.DataFrame({"Case":["R04 original","Same PD, larger loss","Lower trial utilization"],
    "PD (%)":100*pd_case,"Repay gain (€)":g,"Default loss magnitude (€)":l,
    "Weighted gain (€)":weighted_gain,"Weighted loss (€)":weighted_loss,
    "Expected net (€)":vv,"Break-even PD (%)":100*g/(g+l)}).round(4))
fig,a=plt.subplots(figsize=(8,3.7))
prob=np.linspace(0,.18,91)
a.plot(prob*100,expected_value(prob,120,880),color=teal,label="Loss €880",lw=2.2)
a.plot(prob*100,expected_value(prob,120,1680),color=ochre,label="Loss €1,680",lw=2.2)
a.axhline(0,color=slate,lw=1)
a.scatter([8,8,12,100*120/1800],[40,-24,0,0],c=[teal,ochre,teal,ochre],zorder=5)
a.set(xlabel="Model PD (%)",ylabel="Expected net (€)",title="Break-even depends on the contract")
a.legend(loc="upper right",frameon=False)
publish(fig,"04_expected_value")

# %% 10. Rework the examples in the shared AI material (slides 63–68 and 82)
# > The four log odds come from the supplied PowerPoint. The additive scores 10, 13, 12, 15 come from the Perplexity worked example. Neither set is portfolio data.
raw=np.array([-2.75,-2.45,-2.55,-2.15])
sigmoid=lambda z: 1/(1+np.exp(-z))
_,sh_raw=allocate(raw)
_,sh_probability=allocate(100*sigmoid(raw))
_,sh_additive=allocate([10,13,12,15])
np.testing.assert_allclose(sh_raw,[.35,.25])
np.testing.assert_allclose(sh_additive,[3,2])
display(pd.DataFrame({"Revealed input":["Neither","High DTI only","Bureau flag only","Both"],
                       "Raw model log odds":raw,"PD (%)":100*sigmoid(raw)}).round(5))
display(pd.DataFrame({"Feature":["High DTI","Bureau flag"],"Log-odds SHAP":sh_raw,
                      "Probability SHAP (pp)":sh_probability}).round(5))
print("Additive Perplexity game: 10 +", *sh_additive, "= 15.")

# %% 11. Keep masking, attribution and loss games distinct (slides 67–73, 77–80)
# > Choose a reference rule, decide whether the target is prediction or loss, and report the units. Averaging absolute contributions removes signs; it does not use outcomes.
clinic_v=100*np.array([[score(r, l).mean(), score(x, l).mean(), score(r, a).mean(), score(x,a)]
                       for x,a in zip(au,al) for r,l in [(du,dl)]])
factors=np.array([allocate(v)[1] for v in clinic_v])
display(pd.DataFrame(factors,columns=["Utilization (pp)","Prior late (pp)"],index=ids).round(4))
fig,a=plt.subplots(figsize=(7.8,3.5))
for j in range(2):
    a.scatter(factors[:,j],np.repeat(1-j,4),c=[teal,ochre,teal,ochre],s=60)
a.axvline(0,color=slate,lw=.8)
a.set(yticks=[0,1],yticklabels=["Prior late","Utilization"],ylim=(-.5,1.5),
      xlabel="Signed SHAP contribution (pp)",title="Four loans, one contribution per feature and loan")
publish(fig,"05_four_loan_dot_plot")

# Optional fixed-model, marginal-removal SAGE-style loss game.
loss_by_mask=np.mean((y[:,None] - clinic_v/100)**2,axis=0)
loss_game=loss_by_mask[0]-loss_by_mask
_,sh_loss=allocate(loss_game)
display(pd.DataFrame({"Shown inputs":["Neither","Utilization only","Prior late only","Both"],
                      "Brier loss":loss_by_mask,"Brier improvement":loss_game}).round(7))
print("Loss attribution contributions:",sh_loss.round(7))

ale_delta=np.array([-.20,.30,.50])
ale_n=np.array([2,3,5])
ale_steps=ale_delta.cumsum()
ale_center=np.average(ale_steps,weights=ale_n)
ale_final=ale_steps-ale_center
assert abs(np.average(ale_final,weights=ale_n))<1e-14 and np.isclose(ale_center,.29)
display(pd.DataFrame({"Bin size":ale_n,"Local change (pp)":ale_delta,
                      "Accumulated (pp)":ale_steps,"Centered (pp)":ale_final},index=[1,2,3]))

# %% 12. Check a local linear surrogate against the original model (unweighted comparison for slides 74–75)
# > A LIME-style illustration, not a call to the LIME library. Fit a straight line to four nearby model queries with equal weights. Test it on two distinct queries.
x_near=np.array([55,59,60,65])
z_near=100*score(x_near/100,1)
coef=np.polyfit(x_near,z_near,1)
x_check=np.array([58,62])
z_check=100*score(x_check/100,1)
pred_check=np.polyval(coef,x_check)
rmse=np.sqrt(np.mean((pred_check-z_check)**2))
display(pd.DataFrame({"Trial utilization (%)":x_check,"Original PD (%)":z_check,
                      "Surrogate PD (%)":pred_check,"Error (pp)":pred_check-z_check}).round(3))
print(f"RMSE across the two new queries: {rmse:.3f} pp.")

# %% 13. Reproduce the July loan economics from frozen Week 9 scores (slides 85–88)
# > The archived values are synthetic. This replay reads the published recalibrated probabilities and ranks the cohort. It does not retrain the model. Colab can read the original public snapshot if you have not uploaded the included file.
from hashlib import sha256
from io import BytesIO
import os
from urllib.request import urlopen

name = "synthetic_monthly_credit.csv.gz"
expected = "191125438156605dd0c6095f523f462fb87a29bda2a2b1cdba28e1156d912924"
course_url = "https://raw.githubusercontent.com/fkottas/Teaching-Courses/96dab6ffe04f7bb0b2a275c272f889a989ab5e3e/Machine%20Learning%20in%20Finance/2026-2027/lectures/week-09/data/synthetic_monthly_credit.csv.gz"
candidates = (
    root / "data" / name,
    root.parent / "week-09" / "data" / name,
    root.parent.parent / "week-09" / "data" / name,
    root / "lectures" / "week-09" / "data" / name,
    root / "Machine Learning in Finance/2026-2027" / "lectures" / "week-09" / "data" / name,
)
override = os.environ.get("WEEK10_CREDIT_SNAPSHOT")
archive = Path(override) if override else next((p for p in candidates if p.is_file()), None)
if archive is not None:
    data_bytes = archive.read_bytes()
else:
    with urlopen(course_url, timeout=30) as reply:
        data_bytes = reply.read(5_000_001)
if sha256(data_bytes).hexdigest() != expected:
    raise ValueError("Snapshot checksum mismatch. Use the exact Week 9 archive linked in the Week 10 data guide.")
source = pd.read_csv(BytesIO(data_bytes), compression="gzip")
assert len(source) == 36000
july=source.loc[source.origin=="2024-07"].copy()
assert len(july)==1000 and july.p_recal.notna().all()
july["V"] = expected_value(july.p_recal,july.gain_if_paid_eur,july.loss_if_default_eur)
july["gain_branch"]=(1-july.p_recal)*july.gain_if_paid_eur
july["loss_branch"]=july.p_recal*july.loss_if_default_eur
july=july.sort_values(["V","application"],ascending=[False,True]).assign(value_rank=np.arange(1,1001))
july=july.sort_values(["p_recal","application"]).assign(risk_rank=np.arange(1,1001))
cutoff=float(july.loc[july.value_rank==600,"V"].iloc[0])
real=july.set_index("application").loc[[30899,30083]]
for key,val in {"value_rank":[461,774],"risk_rank":[621,572]}.items():
    assert real[key].tolist()==val
assert round(cutoff,2)==-422.94 and round(real.V.iloc[0],2)==-123.55
assert round(real.V.iloc[1],2)==-1205.10
display(real[["p_recal","gain_if_paid_eur","loss_if_default_eur","gain_branch","loss_branch","V",
              "value_rank","risk_rank"]].round(5))
neg=int(((july.value_rank<=600)&(july.V<0)).sum())
print(f"Rank 600: €{cutoff:,.2f}. Slots with negative modeled net value: {neg}.")
fig,a=plt.subplots(figsize=(8,3.8))
win=july.loc[july.value_rank.between(200,900)].sort_values("value_rank")
a.plot(win.value_rank,win.V,color=navy)
a.axhline(0,color=slate,linestyle="--",lw=1,label="Break-even")
a.axvline(600,color=ochre,linestyle="--",lw=1,label="Capacity cutoff")
for ident,c in zip([30899,30083],[teal,ochre]):
    point=real.loc[ident]
    a.scatter(point.value_rank,point.V,color=c,s=45,zorder=5)
    a.annotate(str(ident),(point.value_rank,point.V),xytext=(8,9),textcoords="offset points",color=c)
a.set(xlabel="Expected-value rank (1 is highest)",ylabel="Expected net (€)",
      title="Original July 2024 course simulation")
a.legend(frameon=False)
publish(fig,"06_july_quota")

# %% 14. Export the exact values behind the lecture
# > These values are used to generate the figures and verify the slide arithmetic. Keep the unrounded probabilities in code until the display step.
def vanilla(o):
    if isinstance(o,np.ndarray): return o.tolist()
    if isinstance(o,np.generic): return o.item()
    raise TypeError(type(o))
out={
 "profiles":one,"baseline_cases":donors,"group_game":shared,"phi":phi,"group_phi":group_phi,
 "scenarios":scenarios.to_dict(orient="records"),"audit":{"u":au,"l":al,"y":y,"p":p,"sq":sq,
   "swap_l":after_late,"p_swap":p_swap,"sq_swap":sq_swap,"base":b0,"after":b_swap,
   "reps":[d_u,d_l],"means":[d_u.mean(),d_l.mean()],"freq":[freq_val,freq_n]},
 "response":{"grid":grid,"ice":ice,"pdp":pdp},
 "scales":{"raw":raw,"prob100":100*sigmoid(raw),"raw_phi":sh_raw,"prob_phi":sh_probability},
 "local":{"factors":factors,"loss":loss_by_mask,"loss_effects":sh_loss,
          "surrogate_pd":pred_check,"surrogate_rmse":rmse},
 "credit":{"july":real[["p_recal","gain_if_paid_eur","loss_if_default_eur","gain_branch","loss_branch",
                       "V","value_rank","risk_rank"]].to_dict(orient="records"),
           "ids":[30899,30083],"cut":cutoff,"neg":neg,
           "curve":win[["value_rank","V"]].to_numpy()}}
with (outroot/"worked_results.json").open("w",encoding="utf-8") as file:
    json.dump(out,file,default=vanilla,indent=2,allow_nan=False)
print("All worked identities checked.")


# %% 15. Close the calculation on each edited loan
# > On four held-out rows, first work out which mistakes got larger. Then change the evaluation loss and notice that the definition of importance has changed.
def nll(actual, pred):
    pred = np.clip(np.asarray(pred), 1e-12, 1-1e-12)
    return -np.mean(actual*np.log(pred)+(1-actual)*np.log(1-pred))

added = sq_swap-sq
assert np.isclose(added.mean(),.020000) and np.isclose(added.sum(),.080000)
ll0 = nll(y,p)
ll_reps = np.array([[nll(y,score(au[o],al))-ll0 for o in orders],
                    [nll(y,score(au,al[o]))-ll0 for o in orders]])
display(pd.DataFrame({"Loan":ids,"Added squared error":added}))
display(pd.DataFrame({"Feature":["Utilization","Past late"],
    "Mean added Brier":[d_u.mean(),d_l.mean()],"Mean added log loss (nats)":ll_reps.mean(axis=1)}))

def bars(names, vals, title, unit, filename, add_blank=0.07):
    fig,ax=plt.subplots(figsize=(8,3.8))
    vals=np.asarray(vals)
    ax.bar(names,vals,color=[teal,ochre,navy,slate][:len(vals)],width=.55)
    lo,hi=min(0,vals.min()),max(0,vals.max())
    span=hi-lo or 1
    for i,v in enumerate(vals):
        ax.text(i,v+(add_blank*span if v>=0 else -add_blank*span),f"{v:.5g}",
            ha="center",va="bottom" if v>=0 else "top",weight="bold")
    ax.axhline(0,color=slate,lw=.7)
    ax.set(title=title,ylabel=unit,ylim=(lo-.20*span if lo<0 else 0,hi+.27*span))
    publish(fig,filename)

bars(ids,added,"Which records account for the added Brier loss?","Change in squared error","07_brier_by_loan")
bars(["Utilization","Past late"],ll_reps.mean(axis=1),
     "Repeat the 24 orders with log loss","Mean added log loss (nats)","08_log_loss")

# %% 16. Group correlated signals before testing their reliance
# > Two copied binary signals always agree in the original sample. Observe what a single shuffle, a joint shuffle, and a within-copy shuffle each destroy.
copy_x=np.array([0,0,1,1])
copy_y=np.array([0,0,1,1])
def copy_score(x1,x2):
    return .02+.03*x1+.03*x2
def copy_loss(x1,x2):
    return float(np.mean((copy_y-copy_score(x1,x2))**2))
copy_base=copy_loss(copy_x,copy_x)
flip=copy_x[[2,3,0,1]]
copy_losses=np.array([copy_loss(flip,copy_x),copy_loss(flip,flip),copy_loss(copy_x,copy_x)])
np.testing.assert_allclose([copy_base,*copy_losses],[.4234,.4525,.4834,.4234])
display(pd.DataFrame({"Shuffle":["One copy","Both together","Within other copy"],
                      "Brier":copy_losses,"Added Brier":copy_losses-copy_base}))
bars(["One copy","Both together","Within other copy"],copy_losses-copy_base,
     "Access to two redundant inputs changes with the experiment","Added Brier loss","09_grouped_permutation")

# %% 17. Fit a small decision tree and a logistic model to auditable counts
# > Each feature profile has 100 training loans and 500 distinct test loans. These deliberately constructed counts make the split gains and holdout comparison reproducible. The tree happens to recover the four teaching rule scores.
from sklearn.tree import DecisionTreeClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.tree import plot_tree

# Profiles ordered by (use flag, late flag): (0,0), (0,1), (1,0), (1,1).
pattern=np.array([[0,0],[0,1],[1,0],[1,1]])
train_defaults=np.array([2,3,4,8])
test_defaults=np.array([11,17,21,40])
n_train,n_test=100,500
def loans(per_cell, defaults):
    xx=np.repeat(pattern,per_cell,axis=0)
    yy=np.concatenate([np.r_[np.ones(k,dtype=int),np.zeros(per_cell-k,dtype=int)] for k in defaults])
    return xx,yy
Xtr,ytr=loans(n_train,train_defaults)
Xte,yte=loans(n_test,test_defaults)
tree=DecisionTreeClassifier(criterion="gini",max_depth=2,random_state=10).fit(Xtr,ytr)
m_logit=LogisticRegression(C=1e6,solver="lbfgs",tol=1e-11,max_iter=400).fit(Xtr,ytr)
prob_tree=tree.predict_proba(pattern)[:,1]
prob_logit=m_logit.predict_proba(pattern)[:,1]
beta=np.r_[m_logit.intercept_[0],m_logit.coef_[0]]
np.testing.assert_allclose(prob_tree,train_defaults/n_train)
np.testing.assert_allclose(prob_logit,sigmoid(beta[0]+pattern@beta[1:]))
assert tree.tree_.feature[0]==0 and tree.tree_.node_count==7
display(pd.DataFrame({"Training defaults":train_defaults, "Test defaults":test_defaults,
 "Tree PD":prob_tree, "Logit PD":prob_logit, "Test default rate":test_defaults/n_test},
 index=["Low / no","Low / late","High / no","High / late"]))
print("Logistic coefficients [intercept, high-use flag, late flag]:",beta.round(6))
fig,ax=plt.subplots(figsize=(9,4.7))
plot_tree(tree,feature_names=["High-use flag","Late flag"],class_names=["No default","Default"],
          node_ids=True,filled=True,rounded=False,fontsize=9,ax=ax)
ax.set_title("A fitted tree recovers 2%, 3%, 4% and 8% in its leaves",loc="left",weight="bold")
publish(fig,"10_small_fitted_tree")
fig,ax=plt.subplots(figsize=(8,3.7))
ix=np.arange(4)
for off,vals,col,label in [(-.22,100*prob_tree,teal,"Tree PD"),
                         (0,100*prob_logit,ochre,"Logit PD"),
                         (.22,100*test_defaults/n_test,navy,"Test default rate")]:
    ax.bar(ix+off,vals,width=.21,color=col,label=label)
ax.set(xticks=ix,xticklabels=["Low/no","Low/late","High/no","High/late"],
       title="Two fits on the same training inputs",ylabel="PD or realized rate (%)",ylim=(0,10))
ax.legend(loc="upper left",frameon=False)
publish(fig,"11_fitted_model_comparison")

# %% 18. Trace the root split and sum weighted Gini decreases
# > Impurity measures how mixed the binary outcomes are in a node. Mean decrease in impurity adds the training-wide weighted reductions from every split using a feature.
def gini_prob(q):
    return 2*q*(1-q)
parent=q0=ytr.mean()
grand=gini_prob(q0)
rootq=np.array([[.025,.060],[.030,.055]])
root_after=gini_prob(rootq).mean(axis=1)
root_gain=grand-root_after
tr=tree.tree_
gains=[]
for v in [0,1,4]:
    le,ri=tr.children_left[v],tr.children_right[v]
    if le!=-1:
        frac=tr.weighted_n_node_samples[v]/len(ytr)
        imp=tr.impurity[v]-(tr.impurity[le]*tr.weighted_n_node_samples[le]
             +tr.impurity[ri]*tr.weighted_n_node_samples[ri])/tr.weighted_n_node_samples[v]
        gains.append((int(v),int(tr.feature[v]),float(frac),float(imp),float(frac*imp)))
md=np.array([sum(r[-1] for r in gains if r[1]==j) for j in (0,1)])
np.testing.assert_allclose(md/md.sum(),tree.feature_importances_)
display(pd.DataFrame(gains,columns=["Node","Feature index","Share of rows","Local Gini gain","Weighted gain"]))
print("Root candidate gains:",root_gain,"normalized MDI:",md/md.sum())
bars(["High use","Late flag"],1e4*root_gain,"Which root split removes more impurity?",
     "Binary Gini reduction × 10,000","12_candidate_split_gain")

# %% 19. Drop and refit, then repeat a fixed-model shuffle
# > Drop-and-refit and permutation both use the same test loans, but answer different questions. Error bars here are variation over shuffles of a fixed dataset, not sampling confidence intervals.
def test_brier(pred):
    return np.mean((yte-np.asarray(pred))**2)
models=[tree,m_logit]
test0=np.array([test_brier(m.predict_proba(Xte)[:,1]) for m in models])
tree_subset=[]
for j in [0,1]:
    kept=[k for k in [0,1] if k!=j]
    sub=DecisionTreeClassifier(max_depth=2,random_state=10).fit(Xtr[:,kept],ytr)
    tree_subset.append(test_brier(sub.predict_proba(Xte[:,kept])[:,1]))
loco=np.array(tree_subset)-test0[0]
rg=np.random.default_rng(108)
reps=np.zeros((100,2,2))
for b in range(100):
    for j in range(2):
        ix=rg.permutation(len(yte))
        xx=Xte.copy()
        xx[:,j]=xx[ix,j]
        for m_idx,m in enumerate(models):
            reps[b,m_idx,j]=test_brier(m.predict_proba(xx)[:,1])-test0[m_idx]
rep_mean=reps.mean(axis=0)
display(pd.DataFrame(rep_mean,index=["Tree","Logit"],columns=["Shuffle high use","Shuffle late"]))
print("Two original test losses",test0,"drop and refit test losses",tree_subset,"changes",loco)
print("Tree, first feature: 5th, 50th, 95th percentiles",np.quantile(reps[:,0,0],[.05,.50,.95]))
fig,ax=plt.subplots(figsize=(8,3.8))
ax.bar(np.arange(2)-.18,1000*rep_mean[0],.36,color=teal,label="Frozen tree")
ax.bar(np.arange(2)+.18,1000*rep_mean[1],.36,color=ochre,label="Frozen logistic model")
ax.set(xticks=[0,1],xticklabels=["High-use flag","Past late"],ylabel="Mean added Brier × 1,000",
       title="Fixed-model permutation, by trained model")
ax.legend(loc="upper right",frameon=False)
publish(fig,"13_trained_model_pfi")
fig,ax=plt.subplots(figsize=(8,3.8))
ax.hist(1000*reps[:,0,0],bins=np.linspace(-.75,2.25,13),color=teal,edgecolor="white")
for v in np.quantile(1000*reps[:,0,0],[.05,.95]):
    ax.axvline(v,color=ochre,ls="--",lw=1.3)
ax.set(xlabel="Added Brier × 1,000",ylabel="Draw count",title="The same feature has different loss changes across shuffles")
publish(fig,"14_repeat_spread")

# %% 20. Recover SHAP with mask regression and with tree branch counts
# > KernelSHAP fits a linear approximation to masked scores, subject to the known empty and full scores. With probability predictions and branch weights from this balanced tree, the count-based game independently returns the four-reference explanation.
coeff_grid=np.linspace(0,6,121)
wls=.5*((coeff_grid-2)**2+(5-coeff_grid)**2)
design=np.array([[1.],[-1.]])
target=np.array([4.-2.,3.-8.])
solution=np.linalg.lstsq(np.sqrt(.5)*design,np.sqrt(.5)*target,rcond=None)[0][0]
assert abs(solution-3.5)<1e-12 and coeff_grid[wls.argmin()]==3.5
assert tr.n_node_samples[0]==400 and tr.n_node_samples[1]==200
def tree_expect(mask,node=0):
    if tr.children_left[node]==-1:
        return float(tr.value[node,0,1]/tr.value[node,0].sum())
    feat=tr.feature[node]
    left,right=tr.children_left[node],tr.children_right[node]
    if feat in mask:
        return tree_expect(mask,right)
    return sum(tr.n_node_samples[k]/tr.n_node_samples[node]*tree_expect(mask,k) for k in (left,right))
tree_game=100*np.array([tree_expect(s) for s in [set(),{0},{1},{0,1}]])
_,tree_phi=allocate(tree_game)
np.testing.assert_allclose(tree_game,shared)
np.testing.assert_allclose(tree_phi,group_phi)
display(pd.DataFrame({"Mask":["Neither","Use only","Late only","Both"],"Tree branch average (%)":tree_game}))
print("Kernel regression with D01: 3.5 and 2.5 pp; tree with count reference:",tree_phi)
fig,ax=plt.subplots(figsize=(8,3.7))
ax.plot(coeff_grid,wls,color=teal,lw=2.3)
ax.scatter([3.5],[2.25],c=ochre,zorder=4)
ax.annotate("Minimum (3.5 pp, 2.25)",(3.5,2.25),xytext=(8,12),textcoords="offset points")
ax.set(xlabel="Candidate utilization share (pp)",ylabel="Weighted error (pp²)",
       title="The fit balances the two middle masks")
publish(fig,"15_kernelshap_objective")

# %% 21. Read a weighted local explanation and test a rule
# > Local regression asks what approximation fits near a selected point. A local rule instead asks how often a decision stays fixed for records satisfying a condition.
t=x_near-60
weights=np.exp(-.5*(t/3)**2)
center_x=np.average(t,weights=weights)
center_y=np.average(z_near,weights=weights)
wb=np.sum(weights*(t-center_x)*(z_near-center_y))/np.sum(weights*(t-center_x)**2)
wa=center_y-wb*center_x
weighted_pred=wa+wb*(x_check-60)
weighted_rmse=np.sqrt(np.mean((weighted_pred-z_check)**2))
display(pd.DataFrame({"Trial use":x_near,"True model PD (%)":z_near,"Kernel weight":weights}).round(5))
print("PD approximated by a + b × (use − 60):",wa,wb,"RMSE on unseen queries:",weighted_rmse)
fig,ax=plt.subplots(figsize=(8,3.8))
xx_near=np.linspace(54,66,100)
ax.step([54,60,66],[3,8,8],where="post",color=navy,lw=2,label="Original tree")
ax.plot(xx_near,wa+wb*(xx_near-60),color=ochre,lw=2.2,label="Weighted straight line")
ax.scatter(x_near,z_near,s=36+65*weights,c=teal,label="Fit queries (size = weight)",zorder=4)
ax.set(xlabel="Trial utilization (%)",ylabel="PD (%)",title="A straight line smooths the boundary")
ax.legend(loc="upper left",frameon=False)
publish(fig,"16_lime_weighted_fit")
review=tree.predict_proba(Xte)[:,1]>=.07
cover_rules=[Xte[:,0]==1,Xte[:,1]==1,np.all(Xte==1,axis=1)]
rule_precision=np.array([review[r].mean() for r in cover_rules])
rule_coverage=np.array([r.mean() for r in cover_rules])
np.testing.assert_allclose(rule_precision,[.5,.5,1])
np.testing.assert_allclose(rule_coverage,[.5,.5,.25])
display(pd.DataFrame({"Rule":["High use","Past late","Both"],
  "Coverage":rule_coverage,"Matches review decision among covered":rule_precision}))

# %% 22. Distinguish signed prediction shares, loss shares, and the centered ALE curve
# > Use the same input conventions throughout. The three diagnostics use different units and denominators.
absolute=np.mean(np.abs(factors),axis=0)
print("Mean absolute SHAP (probability points):",absolute)
print("SAGE-style shares (Brier units):",sh_loss)
bars(["Utilization","Past late"],absolute,"Average the magnitudes, not the signed values",
      "Mean absolute contribution (pp)","17_mean_absolute_shap")
bars(["Utilization","Past late"],sh_loss,"Allocate the reduction in Brier loss",
     "SAGE-style loss contribution","18_sage")
edges2=np.array([.20,.55,.67,.80])
bins=np.digitize(au,edges2[1:-1],right=False)
counts2=np.bincount(bins,minlength=3)
delta2 = np.array([100*np.mean(score(edges2[k+1],al[bins==k])-score(edges2[k],al[bins==k]))
                   for k in range(3)])
acc2=np.cumsum(delta2)
center2=np.average(acc2,weights=counts2)
ale2=acc2-center2
np.testing.assert_allclose(delta2,[0,2,0])
np.testing.assert_allclose(ale2,[-1,1,1])
display(pd.DataFrame({"Rows":counts2,"Bin move (pp)":delta2,
 "Accumulated (pp)":acc2,"Centered (pp)":ale2},index=["20–<55%","55–<67%","67–80%"]))
bars(["20–<55%","55–<67%","67–80%"],ale2,"Accumulate local effects, then subtract the row-weighted average",
      "Centered ALE (pp)","19_actual_ale")

# %% 23. Compute an integrated-gradient explanation for a one-unit network
# > Both features are scaled to [0, 1]. The network here is a separate fixed illustration. The attribution path interpolates input coordinates, not valid customer actions.
tt=np.linspace(0,1,101)
nn_pd=2+6*np.maximum(0,2*tt-1)
partial=np.where(tt>.5,6.,0.)
ig=np.array([6*.5,6*.5])
assert nn_pd[-1]-nn_pd[0]==ig.sum()
print("Baseline PD, R04 PD, IG terms in pp:",nn_pd[0],nn_pd[-1],ig)
fig,ax=plt.subplots(figsize=(8,3.7))
ax.step([0,.5,1],[0,6,6],where="post",color=teal,lw=2.2)
ax.fill_between([.5,1],0,6,color=teal,alpha=.16)
ax.text(.58,2.5,"Area = 0.5 × 6 = 3",color=teal,weight="bold")
ax.set(xlabel="Progress α from reference to R04",ylabel="Partial derivative (pp per feature unit)",
       ylim=(0,7.2),title="Integrate the gradient along the path")
publish(fig,"20_integrated_gradients")

# %% 24. Save the exact values behind the additional charts
# > A publication check compares the actual slide values against these outputs. The original course archives are not modified.
prod={
 "row_added":added,"logloss":[ll0,*ll_reps.mean(axis=1)],
 "copy_losses":[copy_base,*copy_losses],
 "training":{"labels":train_defaults,"test_defaults":test_defaults,"profile_tree":prob_tree,
    "profile_logit":prob_logit,"beta":beta,"root_impurity":grand,"root_after":root_after,
    "root_gain":root_gain,"gains":gains,"mdi":md/md.sum(),"test_brier":test0,
    "drop_losses":tree_subset,"drop_brier":loco,"pfi":rep_mean,
    "repeat_values":1000*reps[:,0,0],"repeat_ends":1000*np.quantile(reps[:,0,0],[.05,.50,.95])},
 "kernel":{"candidate":coeff_grid[::5],"objective":wls[::5]},
 "tree":{"game":tree_game,"shares":tree_phi},
 "lime":{"x":x_near,"y":z_near,"weights":weights,"alpha":wa,"beta":wb,
         "check":weighted_pred,"rmse":weighted_rmse},
 "anchors":{"precision":rule_precision,"coverage":rule_coverage},
 "mean_abs":absolute,"sage":{"loss":loss_by_mask,"share":sh_loss},
 "ale":{"delta":delta2,"count":counts2,"accum":acc2,"center":center2,"result":ale2}}
with (root/"quantitative_results.json").open("w",encoding="utf-8") as file:
    json.dump(prod,file,default=vanilla,indent=2,allow_nan=False)
print("All supplemental charts and arithmetic verified.")
