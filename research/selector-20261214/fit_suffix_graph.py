"""Construct positive integer weights from the complete delay-20 cap table."""
from argparse import ArgumentParser

import numpy as np

from check_suffix_graph import N, Q, TARGET, require


def successors(weights):
    # Each half has the same two possible carries. Merge adjacent suffix
    # columns for the unobserved bit, reversing their order after reflection.
    y = N + (np.arange(N+2)-N)//2
    left = np.maximum(weights[y], weights[y+1])
    right = np.maximum(weights[N+1-y], weights[N-y])
    halves = [a.reshape(N+2, Q//2, 2).max(axis=2) for a in (left, right)]
    return np.hstack((halves[0], halves[1][:, ::-1]))


def fit(local):
    require(local.shape == (N+2, Q), "wrong dimensions")
    require(24810000 <= local.min() <= local.max() <= 24824000, "invalid cap")
    weights = np.full(local.shape, 10**10, dtype=np.int64)
    for step in range(1000):
        require(1 <= weights.min() <= weights.max() <= 10**11, "range exceeded")
        # 24824000 * 10^11 + TARGET < 2^62.
        needed = (local*successors(weights)+TARGET-1)//TARGET
        if np.all(needed <= weights):
            print(step, "updates, largest weight", weights.max())
            return weights
        weights = np.maximum(needed, weights)
    raise ValueError("weight search inconclusive")


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rows", help="concatenated output of check_suffix20")
    parser.add_argument("local", help="output caps without x tags")
    parser.add_argument("weights", help="output integer weights")
    args = parser.parse_args()
    rows = np.loadtxt(args.rows, dtype=np.int64, comments=None)
    require(rows.shape == (N+2, Q+1), "incomplete input")
    require(np.array_equal(rows[:, 0], np.arange(-N, 2)), "wrong row order")
    local = rows[:, 1:]
    weights = fit(local)
    print(local.size, "caps from", local.min(), "to", local.max())
    np.savetxt(args.local, local, fmt="%d")
    np.savetxt(args.weights, weights, fmt="%d")


if __name__ == "__main__":
    main()
