# Direct split-chain degree checks

The [audit](degree.md) separates exact records in the merged dataset from unresolved inputs in the parent experiment. The [proposed bound](extension.md) is a written argument for review. No new formal verification or benchmark claim is made.

Use Python 3.10 or later from this directory with assertions enabled. The scripts read the two existing experiment files and regenerate the adjacent CSV tables. No additional packages or network access are required.

```sh
python3 check_degree.py
python3 verify_inputs.py
python3 check_lemma.py
python3 extension.py
```

The first check pins both original Git blobs. The second validates the exceptional inputs by interpolation. The third checks finite examples of the proposed closure argument. The last computes coefficients for eight source cases and emits analytic bounds for 36 admissible extensions. Those bounds are conditional on the written proof.
