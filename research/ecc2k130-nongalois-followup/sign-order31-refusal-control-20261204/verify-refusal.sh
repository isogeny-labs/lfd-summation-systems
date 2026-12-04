#!/usr/bin/env bash
# Test-only scratch continuation qualification; production source stays unchanged.
set -euo pipefail
root=research/ecc2k130-nongalois-followup
source="$root/sign-order31-actual-carry-fold-20261203/actual_carry.rs"
test "$(git hash-object "$source")" = df32250cdd61f35ebabcba9c7a8e55bdcb90f512
sha256sum "$source" "$0"
out="$(mktemp -d)"
trap 'rm -rf "$out"' EXIT
cat > "$out/control.rs" <<'RUST'
use super::*;

#[derive(Clone, Copy, Debug, Eq, PartialEq)]
enum Kind { Core, Arm, Project }
#[derive(Debug)]
struct Probe {
    enabled: bool,
    force: Option<Kind>,
    tail: usize,
    refused: Option<(Kind, bool)>,
    extra: u64,
    first_guard_entry: Option<u64>,
    snapshot: Option<(Vec<usize>, Vec<u32>, Vec<u64>)>,
}
impl Probe {
    fn new(e: usize, enabled: bool, force: Option<Kind>) -> Self {
        Self { enabled, force, tail:e, refused:None, extra:0,
            first_guard_entry:None, snapshot:None }
    }
    fn event(&mut self, words: &mut [u32], q: usize, kind: Kind,
        payload: &[u32], meter: &mut ProjectionMeter<'_>) -> Result<(), ProjectionStop> {
        if !self.enabled { return Ok(()); }
        if self.first_guard_entry.is_none() {
            self.first_guard_entry = Some(meter.budget.used);
        }
        // Explicit test-model charge: one enabled guard; one per optional
        // word store. The pre-existing projected-destination charge is not
        // repeated. Disabled-flag checks and test snapshots are not priced.
        meter.extra(1, "capture-guard")?;
        self.extra += 1;
        let next_q = q + usize::from(kind == Kind::Project);
        let width = payload.len();
        let capacity_ok = next_q <= self.tail && width <= self.tail - next_q;
        // A forced witness must have passed the unforced guard at this event.
        // Otherwise record a natural refusal even when the requested kind matches.
        let forced = capacity_ok && self.force == Some(kind);
        if forced || !capacity_ok {
            self.refused = Some((kind, forced));
            self.enabled = false;
            return Ok(());
        }
        if width != 0 {
            meter.extra(width as u64, "capture-store")?;
            self.extra += width as u64;
            self.tail -= width;
            words[self.tail..self.tail+width].copy_from_slice(payload);
        }
        Ok(())
    }
}

fn fixture(support: &[Exp]) -> (Graph, Reverse, Box4, Budget) {
    let p = power(poly(support),3).unwrap();
    let b = Box4::new(&p).unwrap();
    assert!(b.size() <= 128);
    let r = Residues::new(&b,4);
    let mut meter = Budget::new();
    let d = quotient_distances(&p,&b,&r,3,&mut meter).unwrap();
    let cls = classes(&p,&b,&r,3,&d,&mut meter).unwrap();
    let (g,rev) = graph_from_classes(&b,&r,&cls,&mut meter).unwrap();
    (g,rev,b,meter)
}
fn run(support: &[Exp], enabled: bool, force: Option<Kind>, limit: u64)
    -> (Result<ProjectionCounts,ProjectionStop>, Probe, u64) {
    let (g,rev,b,mut budget) = fixture(support);
    assert!(budget.used <= limit);
    budget.limit = limit;
    let mut probe = Probe::new(g.edge.len(),enabled,force);
    let result = diagnostic_mode(&g,rev,&b,3,&mut budget,&mut probe).map(|(c,_)| c);
    (result,probe,budget.used)
}
#[test]
fn actual_diagnostic_refusal_matched() {
    let mut supports = Vec::new();
    for mask in 1u32..64 {
        supports.push((0u16..6).filter(|&i| mask & (1u32 << i) != 0)
            .map(|i| [i,0,0,0]).collect::<Vec<_>>());
    }
    supports.push(vec![[3,2,0,0],[4,3,0,0],[5,2,0,0]]);
    let mut natural = [0usize;2];
    let mut injected = [0usize;3];
    let mut budget_witness = 0usize;
    for support in &supports {
        let (g,rev,b,mut meter) = fixture(support);
        let original = cyclic_project(&g,rev,&b,3,&mut meter).unwrap();
        let (base,base_probe,base_used) = run(support,false,None,PAIR_CAP);
        let base = base.unwrap();
        assert_eq!(base,original);
        assert_eq!(base_used,meter.used);
        assert_eq!(base_probe.extra,0);
        for force in [None,Some(Kind::Core),Some(Kind::Arm),Some(Kind::Project)] {
            let (result,probe,used) = run(support,true,force,PAIR_CAP);
            let mut result = result.unwrap();
            assert_eq!(probe.snapshot,base_probe.snapshot);
            assert_eq!(used,base_used+probe.extra);
            result.extra_units -= probe.extra;
            assert_eq!(result,base);
            if force.is_none() {
                let expected = base.q+2*base.p+base.core_states > g.edge.len() as u64;
                assert_eq!(probe.refused.is_some(),expected);
                natural[usize::from(expected)] += 1;
                if let Some(entry) = probe.first_guard_entry {
                    let (stopped,limited,spent) = run(support,true,None,entry);
                    assert!(matches!(stopped,Err(ProjectionStop::Cap{
                        cap:Cap::Work,stage:"capture-guard",..})));
                    assert_eq!(spent,entry);
                    assert_eq!(limited.refused,None);
                    assert_eq!(limited.extra,0);
                    assert!(limited.snapshot.is_none());
                    budget_witness += 1;
                }
            } else if let Some((kind,true)) = probe.refused {
                assert_eq!(Some(kind),force);
                injected[match kind {Kind::Core=>0,Kind::Arm=>1,Kind::Project=>2}] += 1;
            }
        }
    }
    assert_eq!(natural,[49,15]);
    assert!(injected.iter().all(|&n| n>0), "missing forced refusal kind");
    assert!(budget_witness>0);
    println!("diagnostic_refusal natural={natural:?} forced={injected:?} budget_guard={budget_witness}");
}
RUST
python3 - "$source" "$out/control.rs" "$out/actual.rs" <<'PY'
from pathlib import Path
import sys
src, ctl, dst = map(Path,sys.argv[1:])
s = src.read_text()
start = "fn cyclic_project_mode("
end = "\n#[derive(Debug)]\nstruct ValuationRow"
assert s.count(start) == 1 and s.count(end) == 1
a = s.index(start)
b = s.index(end,a)
f = s[a:b]
anchors = [
("fn cyclic_project_mode(", "fn diagnostic_mode("),
("    replace_fold: bool,\n) -> Result<(ProjectionCounts, u64), ProjectionStop> {",
 "    probe: &mut Probe,\n) -> Result<(ProjectionCounts, u64), ProjectionStop> {\n    let replace_fold = false;"),
("            seen_core += 1;",
 "            seen_core += 1;\n            probe.event(&mut reverse.edge,q,Kind::Core,&[v as u32],&mut meter)?;"),
("                p += 1;",
 "                p += 1;\n                probe.event(&mut reverse.edge,q,Kind::Arm,&[v as u32,w as u32],&mut meter)?;"),
("                reverse.edge[q] = g.edge[i];",
 "                probe.event(&mut reverse.edge,q,Kind::Project,&[],&mut meter)?;\n                reverse.edge[q] = g.edge[i];"),
("    reverse.offset[n] = q;",
 "    reverse.offset[n] = q;\n    probe.snapshot = Some((reverse.offset.clone(),reverse.edge[..q].to_vec(),arms.clone()));"),
("assert_eq!(meter.extra_units, 4 * n as u64 + 1 + p + 3 * q + terms * h + delta);",
 "assert_eq!(meter.extra_units, 4 * n as u64 + 1 + p + 3 * q + terms * h + delta + probe.extra);"),
("assert!(meter.extra_units <= 4 * n as u64 + 1 + 3 * a + 3 * ec + delta);",
 "assert!(meter.extra_units <= 4 * n as u64 + 1 + 3 * a + 3 * ec + delta + probe.extra);"),
]
for old,new in anchors:
    assert f.count(old) == 1,old
    f = f.replace(old,new)
dst.write_text(s+"\n#[cfg(test)]\nmod diagnostic_refusal {\n"+ctl.read_text()+"\n"+f+"\n}\n")
print("unique scratch rewrite anchors",len(anchors))
PY
rustc +1.90.0 --version --verbose
rustc +1.90.0 --edition=2021 -O -C overflow-checks=yes -D warnings --test "$out/actual.rs" -o "$out/actual"
timeout 90s "$out/actual" diagnostic_refusal::actual_diagnostic_refusal_matched --nocapture --test-threads=1
