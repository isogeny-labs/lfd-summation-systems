# Five-summand Gröbner-stage replay status

The [frozen protocol](PROTOCOL.md) and [serial runner](run.py)
source-pin all 12 [five-summand inputs](../curve25519-torus-five-solver-20261128/REPORT.md)
and msolve 0.11.0. They require one-thread, fresh-process
`-g 2 -c 0 -v 2` runs across all four target branches of each
torus direct, torus circuit, and random-control arm. Each row has a
30-second cap and retains raw logs and file hashes. The [auditor](analyze.py)
separates completed, censored, erroneous, and unrun rows; only a
completed row can have an exact logged maximum F4 degree.

**Current status: 0 completed, 0 censored, 12 unrun.** Three
[preflight records](prechecks.jsonl) showed 54.11%, 34.32%, and
46.22% idle CPU, all below the frozen 65% threshold. The runner therefore
started no solver process. The [session](session.json) records the
solver binary SHA-256, version, flags, input-manifest hash, and
30-second cap. The [audit](audit.json) records every unrun arm.

When the host passes preflight, replay with
`PYTHONDONTWRITEBYTECODE=1 python3 experiments/curve25519-torus-five-gb-20261128/run.py`,
then run `analyze.py` from the same directory. The script checks host
load before each branch and stops if conditions change. Any completed
GB measurements will remain a fixed 14-bit, one-target diagnostic;
they do not establish an `O(p^(2/5))` IC algorithm.

SHA-256: `PROTOCOL.md` `c41377ddcc74ee9c6a592372af60c1ed3e8c6a1aa54904893f0e40806e881e0e`;
`run.py` `489ba9d53d49631ad72ca6aa06c082fa6eb78f33e82e2a4d7f739effdfcf2bc2`;
`analyze.py` `c1e6796c4f6fc7a8ae80ffc34e291f5ddf6ed8cf23b0d8434d0ab171726c2258`;
`session.json` `575fec453398c2c1d6af990dad8ccca58797b78c81f92811e7d5085e331486a5`;
`prechecks.jsonl` `7141280d13324c489332ed5ff77381286088832512f5d56383553d1932031642`;
`audit.json` `9973f598d4bc98113d00eddb6e6100e4d79dd392ef411c8590bdeb363f3d3800`.
