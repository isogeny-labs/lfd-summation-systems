"""Check the mixed queue comparison using logs from the middle and successor tests.

Use --partial to examine work in progress. Only complete logs are accepted
by default. --missing emits the increasing list of required successor inputs
not yet certified. The log producers must use the same signed parent.
"""
import argparse
from itertools import product
from pathlib import Path
import re
import sys

D, M, N = 14, 11, 8256
LO, MID, HI = 2481848, 2481880, 2481912  # divisor 10^5


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def lower_bound():
    from fractions import Fraction
    from check_center_states import transitions as carries
    from check_close_states import comparison, geometry
    from check_counterexample import raw_mesh

    m, p, scale = 288, 255, 5*10**9
    n, refined, edge = geometry(m, list(range(2*m+1)))
    mesh = raw_mesh(m)
    require(n == 1152 and len(refined) == 2846 and set(refined) == set(mesh), "mesh")
    require(64*len(mesh)*(len(mesh)+1) == 518563968, "test count")
    require(1284*m*m*scale < 2**59 and 257*m*m*scale**2 < 2**89, "trial bounds")
    require((4*8910+256*359)*m*m*scale < 2**66, "difference")
    for x, y in mesh.values():
        for v, cap in (((x, y), 2*m), ((x, x-2*y), 4*m), ((y-2*x, y), 4*m)):
            require(sum(a for _, a in edge(v)) <= cap, "projection")
    require(carries(p) == 1024, "branches")
    comparison(p, 2, list(range(5)))
    require(Fraction(9927,400) < Fraction(MID,10**5), "other slopes")
    require(Fraction(8910,359)*10**5/MID == Fraction(22275000,22274873) > 1, "gap")
    print(3*len(mesh), "projections, 1024 branches, gap checked")


def transitions():
    # Enumerate the actual carry and low-first prefix, before merging states.
    # down[d] shortens the prefix by one. after preserves its length, moving
    # the old marker into the prefix and using the next bit as new marker.
    down = {}
    after = {}
    for d in range(9, D+1):
        n = 1 << d
        rows = down[d] = {x: set() for x in range(-n, 2)}
        for p, s in product(range(n), (-1, 0, 1)):
            x = s-p
            for i, j, k in product((0, 1), repeat=3):
                t, rem = divmod(s+1+k-(p % 2)-i-j, 2)
                if rem:
                    continue
                require(-1 <= t <= 1, "carry")
                rows[x].add(t-p//2)
                if d != D:
                    continue
                for marker, new in product((0, 1), repeat=2):
                    # The appended k xor twist cannot reach either marker
                    # because c >= 18. Normalize the two states separately.
                    a = x
                    if marker:
                        a = -s-((n-1)^p)
                    q = (p+n*marker)//2
                    b = (-t-((n-1)^q)) if new else t-q
                    after.setdefault(a, set()).add(b)
        for x, ys in rows.items():
            require(ys == {x//2, x//2+1}, ("child", d, x))
    for x, ys in down[D].items():
        require(after[x] == ys | {1-(1<<D)-y for y in ys}, ("polarity", x))
    return down, after


def project(xs, top, first, down):
    groups = {top: set(xs)}
    for d in range(top, first, -1):
        groups[d-1] = {y for x in groups[d] for y in down[d][x]}
    return groups


def read(path, middle, down, partial):
    start, top = (9, M) if middle else (M, D)
    records, bad, totals = [], [], {}
    last_x = -(1<<top)-1
    pending = 0
    lines = Path(path).read_text().splitlines()
    passed = bool(lines and lines[-1] == "passed")
    require(passed or partial, (path, "incomplete run"))
    if passed:
        lines.pop()
        if middle:
            require(lines.pop() == "partial coverage", "missing middle marker")
    for line in lines:
        u = re.fullmatch(r"unresolved (-?\d+)", line)
        if u:
            x = int(u[1])
            require(not totals and last_x < x <= 1 and x not in bad, line)
            bad.append(x)
            continue
        a = re.fullmatch(r"(-?\d+) tested (\d+) visits (\d+) pending (\d+) last (\d+) elapsed [0-9.eE+\-]+", line)
        if a:
            x, tested, visits, pre, last = map(int, a.groups())
            require(not totals and last_x < x <= 1, line)
            if middle:
                require(x == min(1, -(1<<top)+16*len(records)), line)
            fresh = sum(y > last_x for y in bad)
            require(all(y <= x for y in bad) and fresh <= last-pending <= fresh*N, line)
            require(middle or fresh == 0 or bad[-1] == x, line)
            records.append(x)
            last_x, pending = x, last
            continue
        a = re.fullmatch(r"depth (\d+) groups (\d+) computed (\d+) tested (\d+) visits (\d+) deepest (\d+) pending (\d+)", line)
        require(a, (path, line))
        d, calls, computed, count, work, deepest, missed = map(int, a.groups())
        require(d == start+len(totals) and d <= top and 0 <= deepest <= 15, line)
        require(missed <= count <= N*computed <= N*calls and count <= work, line)
        totals[d] = (calls, computed, count, work, missed)
    xs = set(range(-(1<<top), last_x+1)) if middle else set(records)
    if passed:
        require(set(bad) <= xs and len(totals) == top-start+1 and xs, path)
        require(not middle or last_x == 1, "missing final checkpoint")
        groups = project(xs, top, start, down)
        require(all(totals[d][0] == len(groups[d]) for d in groups), "group counts")
        require(totals[start] == (len(groups[start]),)*2+(N*len(groups[start]), visits, pre), "base totals")
        require(tested == totals[start][2] and pending == totals[top][-1], "final counters")
        require(middle or pending == 0, "unresolved low test")
    # Unfinished low runs contribute no certified successors.
    return passed, set(bad), xs if passed or middle else set()


def check(mid, low, partial=False, missing=False):
    down, after = transitions()
    done, bad, _ = read(mid, True, down, partial)
    covered = set()
    for path in low:
        ok, _, xs = read(path, False, down, partial)
        done = done and ok
        covered.update(xs)
    hard = set(bad)
    for d in range(M+1, D+1):
        hard = {x for x, children in down[d].items() if children & hard}
    require(hard == {x for y in bad for x in range(8*y-14, 8*y+8)
                     if -(1<<D) <= x <= 1}, "three-step lift")
    support = {y for x in hard for y in after[x]}
    absent = support-covered
    if missing:
        for y in sorted(absent):
            print(y)
    report = sys.stderr if missing else sys.stdout
    print(len(bad), "pending groups,", len(hard), "lifted,", len(support),
          "successors,", len(hard & support), "overlap,", len(absent),
          "missing", file=report)
    require(partial or (done and not absent), "incomplete mixed coverage")
    # V = weight/MID times U. On a low state use the low bound even
    # if it belongs to the hard set. For each positive branch check
    # its child's weight against the pointwise rate at the parent.
    require(0 < LO < MID < HI and MID**2-LO*HI == 1024, "product slack")
    weight = {x: LO if x in support else MID for x in after}
    for x, ys in after.items():
        r = LO if x in support else HI if x in hard else MID
        require(all(r*weight[y] <= MID*weight[x] for y in ys), ("weight", x))
    print("Mixed coverage verified" if done and not absent else
          "Provisional only, pending set or low tests incomplete", file=report)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("middle")
    p.add_argument("low", nargs="*")
    p.add_argument("--partial", action="store_true")
    p.add_argument("--missing", action="store_true")
    a = p.parse_args()
    check(a.middle, a.low, a.partial, a.missing)
    if not a.partial and not a.missing:
        lower_bound()
