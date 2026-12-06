#!/usr/bin/env python3
"""Reproduce the Week 11 numerical exhibits and export Python PNG and SVG plots."""
# %% Replay the score and declare the observation window
# > These two fixtures are separate from the 16,000-row simulated application history. Reproduce the frozen score and policy logic first.
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.ticker import PercentFormatter, StrMethodFormatter
from IPython.display import display
from case import run

week_dir=Path(__file__).resolve().parents[1]
data=week_dir/"data"/"credit_monitoring.csv.gz"
out=Path.cwd()/"week11_outputs"
out.mkdir(exist_ok=True)
r=run(data)
navy,teal,rust,grey="#172D3F","#116C60","#A34C31","#687D86"
paper="#FCFAF5"
plt.rcParams.update({
    "font.family":"DejaVu Sans","font.size":11,"figure.facecolor":paper,
    "axes.facecolor":paper,"axes.spines.top":False,"axes.spines.right":False,
    "text.color":navy,"axes.labelcolor":navy,"grid.alpha":.18,
    "axes.axisbelow":True,"svg.hashsalt":"nkua-lecture-11"
})

def emit(fig,name):
    fig.tight_layout(pad=1.6)
    fig.savefig(out/(name+".png"),dpi=165,facecolor=paper)
    fig.savefig(out/(name+".svg"),metadata={"Date":None},facecolor=paper)
    display(fig)
    plt.close(fig)

case=r["case"]
q=[case["production"]["p"],case["validated"]["p"]]
fig,ax=plt.subplots(figsize=(8,3.8))
bars=ax.bar(["Stale production input","Independent replay"],q,color=[rust,teal],width=.51)
ax.bar_label(bars,labels=[f"{100*k:.2f}%" for k in q],padding=4,weight="bold")
ax.axhline(.12,color=grey,ls="--",lw=1.4,label="Hard PD cap: 12%")
ax.set(ylabel="Predicted 12-month default risk",ylim=(0,.195),title="One stale input crosses the lending cap")
ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.legend(loc="upper left",frameon=False)
emit(fig,"01_score_replay")
print("Independently replayed log odds:",case["validated"]["z"])
print("Label-eligible rows at 31 July 2026:",r["counts"]["mature"])

# %% Separate early-warning and mature-outcome evidence
# > Read the February 2026 drift signal without filling blank outcomes. Reproduce the fixed reference and inspect the six bin contributions in the results.
mon=pd.DataFrame(r["monthly"])
fig,ax=plt.subplots(figsize=(9,4))
i=np.arange(len(mon))
ax.plot(i,mon.psi,"o-",lw=2.2,ms=4,color=teal,label="DTI PSI")
ax.axhline(.25,color=rust,ls="--",label="Classroom red trigger")
ax.set(ylabel="Population stability index",xticks=i[::2],
       xticklabels=[s[2:] for s in mon.month.iloc[::2]],ylim=(0,.82),
       title="An input alert arrives before mature defaults")
ax.grid(axis="y")
ax.legend(loc="upper left",frameon=False)
emit(fig,"02_input_alert")
display(mon[["month","booked","psi","mob_apr","mob_jul","dpd_n","dpd_o"]].round(4))

# %% Choose a map on June, then test on July
# > Estimate the offset, the joint logit map and isotonic regression only on April–May. Select by June log loss. Test that locked selection on July.
chosen=r["choice"]
comparison=pd.DataFrame({
    "June log loss":{name:r["select"][name]["ll"] for name in r["names"]},
    "July log loss":{name:r["test"][name]["ll"] for name in r["names"]},
    "July Brier":{name:r["test"][name]["brier"] for name in r["names"]},
    "July O/E":{name:r["test"][name]["oe"] for name in r["names"]},
})
display(comparison.round(6))
print("June-selected candidate:",chosen)
print("Paired July log-loss difference and 95% resampling limits:",np.round(r["test_pair_ll"],6))
print("Same 483 loans; interpret interval conditional on this one vintage.")
before, after=r["rel_test"][0],r["rel_test"][r["names"].index(chosen)]
a=np.array([v["obs"] for v in after])
ci=np.array([v["ci"] for v in after]).T
fig,(ax,nb)=plt.subplots(1,2,figsize=(10,4.35),gridspec_kw={"width_ratios":[1.45,1]})
ax.plot([0,.27],[0,.27],ls="--",lw=1,color=grey,label="Perfect calibration")
ax.scatter([v["pred"] for v in before],a,color=navy,s=45,label="Frozen PD",zorder=4)
ax.errorbar([v["pred"] for v in after],a,[a-ci[0],ci[1]-a],fmt="o",capsize=3,
            color=teal,ms=5,label="Offset PD, Wilson interval",zorder=5)
ax.set(xlim=(0,.28),ylim=(0,.28),xlabel="Average PD in each band",ylabel="Observed default rate")
ax.xaxis.set_major_formatter(PercentFormatter(1));ax.yaxis.set_major_formatter(PercentFormatter(1))
ax.legend(loc="upper left",frameon=False,fontsize=8.5)
ax.set_title("July reliability on matched groups",loc="left",weight="bold")
bars=nb.bar(["<3%","3–<6%","6–<9%","9–12%"],[v["n"] for v in after],color=teal,width=.58)
nb.bar_label(bars,padding=3)
nb.set(xlabel="Original PD band",ylabel="Booked loans",ylim=(0,179),title="Same counts for both maps")
emit(fig,"03_july_reliability")

# %% Compare the two rules at a fixed numerical cap
# > Replaying the same threshold is a policy comparison, not a held-out test of the probability model. Original scores were eligible at p <= 12%.
rows=r["replay"]
display(pd.DataFrame([["Frozen",rows["frozen_n"],rows["frozen_v"]],
                      ["Offset",rows["chosen_n"],rows["chosen_v"]]],
    columns=["PD scale","Selected loans","Modeled expected net (€)"]).round(2))
fig,ax=plt.subplots(figsize=(8.6,4.1))
for name,c in [("Frozen PD",navy),(chosen,teal)]:
    ax.plot(r["policy_grid"],[q["n"] for q in r["policies"][name]],"o-",color=c,ms=4,lw=2,label=name)
ax.axvline(.12,color=rust,ls="--",lw=1.2,label="12% cap")
ax.axhline(600,color=grey,ls=":",lw=1.3,label="Capacity")
ax.xaxis.set_major_formatter(PercentFormatter(1))
ax.set(xlabel="Cap on the reported PD",ylabel="Selected loans from 1,000 applications",
       title="The same cap selects different numbers of loans",ylim=(0,660))
ax.legend(frameon=False,loc="lower right",fontsize=9)
ax.grid(axis="y")
emit(fig,"04_policy_cap_replay")

# %% Stress expected value without changing the selected book
# > Multipliers are hypothetical. Hold the original 483 bookings, repayment gain and exposure fixed, then vary both PD and LGD.
x=np.asarray(r["stress"])/1000
fig,ax=plt.subplots(figsize=(7.6,4.5))
im=ax.imshow(x,cmap="YlGn",vmin=75,vmax=360,aspect="auto")
for i in range(len(x)):
    for j in range(len(x[i])):
        ax.text(j,i,f"{x[i,j]:.1f}",ha="center",va="center",weight="bold",
                color="white" if x[i,j]>292 else navy)
ax.set(xticks=range(5),xticklabels=[f"{v:.0%}" for v in r["lgds"]],
       yticks=range(5),yticklabels=[f"{v:.2f}×" for v in r["pd_mult"]],
       xlabel="Loss given default",ylabel="Multiplier of original PD",
       title="Fixed-book portfolio value, € thousands")
fig.colorbar(im,ax=ax,label="Modeled expected net (€k)")
emit(fig,"05_financial_stress")
print(f"Base €{r['stress'][0][0]:,.2f} to severe €{r['stress'][-1][-1]:,.2f}.")
print("Severe scenario loans below break-even:",rows["severe_negative"])

# %% Audit subgroup estimates with an interval and denominator
# > The intervals condition on expected counts and apply to the historical booked population. They are not a test of a difference between two groups.
labels=["Broker","Direct digital","Metro","Regional"]
group=r["groups"]
oe=np.array([v["oe"] for v in group])
bd=np.array([v["oe_ci"] for v in group]).T
fig,ax=plt.subplots(figsize=(8.9,3.6))
ax.errorbar(oe,np.arange(4),xerr=[oe-bd[0],bd[1]-oe],fmt="o",color=teal,capsize=4,lw=2.0)
ax.axvline(1,ls="--",color=grey,lw=1.3)
ax.set(yticks=np.arange(4),yticklabels=[f"{g}  (n={v['n']:,})" for g,v in zip(labels,group)],
       xlim=(.8,2.1),xlabel="Observed / expected",title="Booked subgroups: 95% Poisson intervals")
ax.invert_yaxis()
ax.grid(axis="x")
emit(fig,"06_subgroup_intervals")
print("A statistical disparity, its explanation, and a legal conclusion are separate questions.")
