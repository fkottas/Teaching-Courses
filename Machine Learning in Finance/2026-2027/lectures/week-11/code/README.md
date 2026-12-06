# Reproduce the Week 11 case in Python

Run the classroom analysis with [the Colab notebook](../notebooks/README.md) or clone the repository. From the `week-11` folder, run:

```bash
python -m pip install -r code/requirements.txt
python code/case.py --out week11_worked_results.json
MPLBACKEND=Agg python code/replay_lab.py
```

[`case.py`](case.py) implements the case calculations. It checks the source fields, fits the adjustment on April–May, compares it with other maps on June, evaluates the locked choice on July, and calculates replay, stress and subgroup results. [`replay_lab.py`](replay_lab.py) generates the six plots in a separate `week11_outputs/` folder. The committed [plots](../figures/README.md) and [results](../results/README.md) are reference outputs and will not be overwritten by these commands.

Use the [data dictionary](../data/data_dictionary.md) when changing a selection rule or a denominator. The lab and CLI use the same observed-only data and do not require credentials.

[Back to Week 11](../README.md)
