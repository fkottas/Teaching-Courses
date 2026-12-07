# Week 13 — Capstone Presentation Program

Machine Learning in Finance · MPhil in Economics · National and Kapodistrian University of Athens

Dr. Ferdinantos Kottas · **In person on Wednesday, 3 February 2027, 15:00–18:00 Athens time** (Europe/Athens)

The room will be announced separately.

Students present and defend their own supervised-learning project. This is a presentation session, not a new lecture or lab. The [capstone guide](../../project/README.md) lists the credit-risk, fraud-risk, stock-prediction and portfolio routes. Projects may be individual or in pairs.

## Schedule

There are **up to five projects**. Each project has **15–30 minutes to present**, followed by **15–30 minutes of questions about its code**. The instructor will confirm the team order and time per project once the number of projects is known.

| Registered projects | Presentation per project | Code Q&A per project | Total project time |
|---:|---:|---:|---:|
| 5 | 15 min | 15 min | 150 min |
| 4 | 20 min | 20 min | 160 min |
| 3 | 25 min | 25 min | 150 min |
| 1–2 | 30 min | 30 min | 60–120 min |

These are planning times. With five projects, the program below gives everyone 30 minutes and leaves 30 minutes for setup, a break and closing feedback. With fewer projects, the times and order will be announced separately.

### Five-project timetable (Athens time)

| Session | Presentation or activity | Code Q&A |
|---|---|---|
| Welcome and setup | 15:00–15:10 | — |
| Project 1 | 15:10–15:25 | 15:25–15:40 |
| Project 2 | 15:40–15:55 | 15:55–16:10 |
| Break | 16:10–16:20 | — |
| Project 3 | 16:20–16:35 | 16:35–16:50 |
| Project 4 | 16:50–17:05 | 17:05–17:20 |
| Project 5 | 17:20–17:35 | 17:35–17:50 |
| Closing and shared feedback | 17:50–18:00 | — |

Come ready at the start of the session. Keep your slides, notebook or source code, and key executed results available. In pairs, both students should present and be ready to answer questions about the project code.

## What to show in the presentation

Build a 15-minute core talk. If your slot is longer, use the additional time to explain a model choice, show a robustness check or discuss an error analysis.

| Elapsed time | Evidence to show |
|---|---|
| 0:00–2:00 | **Decision and target.** Who uses the forecast, what action changes, and what is the prediction horizon? |
| 2:00–5:00 | **Data and split.** Name the sources, explain what was known at prediction time, and show how you held out observations. Address one plausible leakage risk. |
| 5:00–7:00 | **Models.** Name a simple baseline and one stronger supervised model. Explain why the comparison is fair. |
| 7:00–11:00 | **Held-out results.** Show both models on the same rows and report a predictive metric and a financial or operational metric. State the cost, capacity or transaction assumptions behind the latter. |
| 11:00–14:00 | **What the results change.** Make a recommendation tied to the decision. Show one example, failure case, calibration check or explanation that matters for that decision. |
| 14:00–15:00 | **Limits and reproducibility.** State the most important limitation, the next test you would run, and where the result can be reproduced. |

One clear comparison is more useful than a slide full of scores. For example, a credit team can compare how many defaults two models catch at the **same review capacity**; a portfolio team can compare **net of transaction costs** on the same test period.

## How to prepare for the code Q&A

Have the executed notebook or runnable Python project open. Be able to find the relevant cell or function, explain what it does, and trace the result back to its inputs. Be prepared to run a short check if asked. Typical questions include:

- **Data and leakage:** Where is the time split defined? Which code fits a transformation on the training data only?
- **Model comparison:** Where are the baseline and main model fitted? How does the code ensure they are evaluated on the same held-out observations?
- **Results:** Which cell produces the main table or plot? Show how one value is computed, including the assumptions behind the financial metric.
- **Reproducibility:** Which inputs, settings and packages would another student need to reproduce the result? What would change if a key assumption changed?

## Before the session

- Check the [submission checklist](assignment/README.md) and course announcement for the room, team order, time allocation, submission channel and deadline.
- Do not paste credentials, confidential records or personally identifying data into slides or notebooks.

The presentation is part of the existing **40% capstone component**, not a separate grade. See the [course hub](../../README.md) for the assessment policy.

[Lecture index](../README.md) · [Capstone guide](../../project/README.md)
