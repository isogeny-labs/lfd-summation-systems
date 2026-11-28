#!/usr/bin/env python3
"""Reproduce the numerical screen that selected the fixed unit in unit_precondition.py.

This heuristic uses double precision only to rank candidates. It is not a
degree proof; unit_precondition.py constructs and checks the selected unit
with exact integer arithmetic.
"""

import argparse
import math
from pathlib import Path
import sys

import numpy as np

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from ppav_unit import build_unit  # noqa: E402

INITIAL_FLIPS = {3, 6, 15, 27, 31, 37, 39, 41, 46, 51, 54, 55, 57, 58,
                 59, 60, 67, 69, 85, 88, 89, 95, 106, 125, 130, 134,
                 138, 152, 159, 204, 211, 225, 229, 243, 253}


def objective_data():
    chosen = build_unit()[1]["chosen_circular_units"]
    conductor = 917
    subgroup = (1, 394, 263)
    embeddings = [next(b for b in range(i, conductor, 131) if b % 7 == 1)
                  for i in range(1, 131)]
    logs = np.array([
        [sum(math.log(abs(math.sin(2*math.pi*a*b*h/conductor) /
                              math.sin(2*math.pi*b*h/conductor)))
             for h in subgroup) for a in chosen]
        for b in embeddings])
    i = np.arange(1, 131)
    m = np.abs(-.5 + math.sqrt(7)/2/np.tan(2*math.pi*i/131))
    cartan = 2 - 2*np.cos(2*math.pi*i/131)
    return chosen, logs, np.log(m) + np.log(cartan)


def objective(x):
    largest = x.max()
    return largest + np.log(np.exp(x-largest).sum())


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--runs", type=int, default=100)
    p.add_argument("--steps", type=int, default=90000)
    args = p.parse_args()
    chosen, logs, base = objective_data()
    rng = np.random.default_rng(20261129)
    initial = np.array([-1 if a in INITIAL_FLIPS else 1 for a in chosen])
    best = (objective(base + logs @ initial), initial.copy())
    for run in range(args.runs):
        signs = best[1].copy() if run % 3 else rng.choice([-1, 1], len(chosen))
        x = base + logs @ signs
        value = objective(x)
        start_temp = 5 if run % 2 else 10
        for step in range(args.steps):
            temp = start_temp * (.02/start_temp)**(step/args.steps)
            j = int(rng.integers(len(chosen)))
            next_x = x - 2*signs[j]*logs[:, j]
            next_value = objective(next_x)
            if next_value < value or rng.random() < math.exp((value-next_value)/temp):
                signs[j] = -signs[j]
                x, value = next_x, next_value
            if value < best[0]:
                best = value, signs.copy()
    print("objective", best[0])
    print("flip_indices", [a for a, sign in zip(chosen, best[1]) if sign < 0])


if __name__ == "__main__":
    main()
