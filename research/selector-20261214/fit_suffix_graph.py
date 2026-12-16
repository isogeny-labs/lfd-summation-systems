"""Construct positive integer weights from local caps for delays 20, 20 and 21 jointly, or all 22 and above."""
from argparse import ArgumentParser

import numpy as np

from check_suffix_graph import N, Q, TARGET, require


COMMON_TARGET = 24816790
TAIL_TARGET = 24817001


def successors(weights):
    # Each half has the same two possible carries. Merge adjacent suffix
    # columns for the unobserved bit, reversing their order after reflection.
    y = N + (np.arange(N+2)-N)//2
    left = np.maximum(weights[y], weights[y+1])
    right = np.maximum(weights[N+1-y], weights[N-y])
    halves = [a.reshape(N+2, -1, 2).max(axis=2) for a in (left, right)]
    return np.hstack((halves[0], halves[1][:, ::-1]))


def fit(local, target=TARGET):
    require(24810000 <= target <= TAIL_TARGET, "invalid target")
    require(local.shape[0] == N+2 and local.shape[1] in (32, 64, Q, 256, 512),
            "wrong dimensions")
    require(24810000 <= local.min() <= local.max() <= 24824000, "invalid cap")
    weights = np.full(local.shape, 10**10, dtype=np.int64)
    for step in range(1000):
        require(1 <= weights.min() <= weights.max() <= 10**11, "range exceeded")
        # 24824000 * 10^11 + TAIL_TARGET < 2^62.
        needed = (local*successors(weights)+target-1)//target
        if np.all(needed <= weights):
            print(step, "updates, largest weight", weights.max())
            return weights
        weights = np.maximum(needed, weights)
    raise ValueError("weight search inconclusive")


def load(path, width):
    rows = np.loadtxt(path, dtype=np.int64, comments=None)
    require(rows.shape == (N+2, width+1), "incomplete input")
    require(np.array_equal(rows[:, 0], np.arange(-N, 2)), "wrong row order")
    local = rows[:, 1:]
    require(24810000 <= local.min() <= local.max() <= 24824000, "invalid input")
    return local


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("rows", help="concatenated output of check_suffix20 or check_gram22")
    parser.add_argument("local", help="output caps without x tags")
    parser.add_argument("weights", help="output integer weights")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--all-tails", action="store_true", help="use nine-bit rows for all delays from 22")
    mode.add_argument("--delay21", metavar="FILE", help="additional eight-bit rows")
    mode.add_argument("--retuned208", choices=("finite", "long"))
    args = parser.parse_args()
    if args.retuned208:
        from check_retuned_graph import FINITE_TARGET, TARGET as long_target
        retuned = FINITE_TARGET if args.retuned208 == "finite" else long_target
        widths = (32, 64, 128, 256) if args.retuned208 == "finite" else (512,)
        local = load(args.rows, sum(widths))
        parts = np.split(local, np.cumsum(widths)[:-1], axis=1)
        weights = np.hstack([fit(part, retuned) for part in parts])
        np.savetxt(args.local, local, fmt="%d")
        np.savetxt(args.weights, weights, fmt="%d")
        return
    local = load(args.rows, 512 if args.all_tails else Q)
    if args.delay21:
        extra = load(args.delay21, 2*Q).reshape(N+2, Q, 2).max(axis=2)
        print(int((extra > local).sum()), "nodes with higher caps at delay 21")
        local = np.maximum(local, extra)
        # Also pay the all-length upper bounds at the two witness nodes.
        for x, q, cap in ((-768, 71, 24817800), (-256, 24, 24818000)):
            local[N+x, q] = max(local[N+x, q], cap)
    target = COMMON_TARGET if args.delay21 else TARGET
    weights = fit(local, TAIL_TARGET if args.all_tails else target)
    print(local.size, "caps from", local.min(), "to", local.max())
    np.savetxt(args.local, local, fmt="%d")
    np.savetxt(args.weights, weights, fmt="%d")


if __name__ == "__main__":
    main()
