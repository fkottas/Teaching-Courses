# Week 12 Python scripts

- [training_step.py](training_step.py) implements the worked 2–2–1 network, the nine manual derivatives, finite differences and the simultaneous update.
- [case12.py](case12.py) reproduces the optional credit benchmark, including the MLP and GRU, learning curves and fixed-capacity lending comparison.
- [requirements.txt](requirements.txt) lists the CPU lab dependencies. The optional PyTorch check is in the [notebook](../notebooks/README.md).

To run the benchmark from `week-12`:

```sh
python -m pip install -r code/requirements.txt
python code/case12.py --data data --out rerun_results.json
```

[Worked mathematics](../reference/mathematics.md) · [Reference results](../results/README.md)
