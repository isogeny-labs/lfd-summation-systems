// Scratch-only derivative of immutable actual_carry.rs; compiled by concatenation.
// Do not run on frozen inputs. No arbitrary-array constructor is exported.
#[cfg(test)]
mod fresh_list_controls {
use super::*;
struct RawCore { ids: Vec<usize>, sizes: Vec<i32>, s: Vec<u8>, core: Vec<usize> }
struct PackedCore { ids: Vec<usize>, sizes: Vec<i32>, s: Vec<u8>, core: Vec<usize>, k: usize }
struct Receipt { before_terminal: u64, boundary: u64, admitted: u64, k: usize, before_alloc: u64, after_guard: u64, cap: usize, finish: usize, seen: usize, final_payload: usize, endpoint_payload: usize }
impl RawCore {
    fn pack(mut self, meter: &mut ProjectionMeter<'_>, m: u64)
        -> Result<PackedCore, (ProjectionStop, Self)> {
        let cost = (8 + m) * self.core.len() as u64 + 2;
        if let Err(stop) = meter.extra(cost, "handoff-admission") {
            return Err((stop, self));
        }
        let mut k = 0usize;
        for &v in &self.core {
            let i = self.ids[v];
            let j = if self.sizes[i] > 0 { 0 } else { -self.sizes[i] };
            self.ids[v] = i | ((j as usize) << 18);
            self.sizes[i] = -(j + 1);
            k = k.max((j + 1) as usize);
        }
        Ok(PackedCore { ids: self.ids, sizes: self.sizes, s: self.s, core: self.core, k })
    }
}
fn verify_oracle(g: &Graph, raw: &[usize], sizes: &[i32], p: &PackedCore) {
    let n = raw.len();
    assert!(n <= 128);
    let mut reach = vec![vec![false; n]; n];
    for v in 0..n {
        reach[v][v] = true;
        for &w in g.neighbors(v) { reach[v][w as usize] = true; }
    }
    for h in 0..n {
        for v in 0..n {
            if reach[v][h] {
                for w in 0..n {
                    let bit = reach[h][w];
                    reach[v][w] |= bit;
                }
            }
        }
    }
    let same = |v: usize, w: usize| reach[v][w] && reach[w][v];
    let expected_core: Vec<_> = (0..n).filter(|&v| p.s[v] == 0).collect();
    assert_eq!(p.core, expected_core);
    let mut expected_k = 0;
    for v in 0..n {
        let i = raw[v];
        assert_eq!(p.ids[v] & ((1usize << 18) - 1), i);
        for w in 0..n { assert_eq!(raw[v] == raw[w], same(v,w)); }
        let size = (0..n).filter(|&w| same(v,w)).count();
        let count = (0..n).filter(|&w| same(v,w) && p.s[w] == 0).count();
        assert_eq!(sizes[i], size as i32);
        assert_eq!(p.sizes[i], if count == 0 { size as i32 } else { -(count as i32) });
        expected_k = expected_k.max(count);
        if p.s[v] == 0 {
            let rank = (0..v).filter(|&w| same(v,w) && p.s[w] == 0).count();
            assert_eq!(p.ids[v] >> 18, rank);
        } else { assert_eq!(p.ids[v], raw[v]); }
    }
    assert_eq!(p.k, expected_k);
}
fn handoff_project(
    g: &Graph,
    mut reverse: Reverse,
    b: &Box4,
    k: u32,
    budget: &mut Budget,
    replace_fold: bool,
    m: u64,
    fresh: bool,
    inject_alloc: bool,
    cap_limit: usize,
) -> Result<(ProjectionCounts, u64, Receipt), ProjectionStop> {
    assert!((1..=2).contains(&m));
    assert!(replace_fold && k == 3 && b.size() <= 128 && usize::BITS >= 64);
    if replace_fold && k != 3 {
        return Err(ProjectionStop::Invalid("replacement-k"));
    }
    let n = b.size() as usize;
    let e = g.edge.len();
    if !(2..=3).contains(&k)
        || g.offset.len() != n + 1
        || reverse.offset.len() != n + 1
        || g.coefficient.len() != e
        || reverse.edge.len() != e
        || g.offset.first() != Some(&0)
        || g.offset.last() != Some(&e)
        || reverse.offset.first() != Some(&0)
        || reverse.offset.last() != Some(&e)
        || budget.used > budget.limit
        || budget.limit > PAIR_CAP
    {
        return Err(ProjectionStop::Invalid("dimensions"));
    }
    if b.size() > STATE_CAP
        || g.offset.capacity() as u64 > STATE_CAP + 1
        || reverse.offset.capacity() as u64 > STATE_CAP + 1
    {
        return Err(ProjectionStop::Cap {
            cap: Cap::State,
            stage: "input-capacity",
            extra_units: 0,
        });
    }
    if e as u64 > EDGE_CAP
        || g.edge.capacity() as u64 > EDGE_CAP
        || g.coefficient.capacity() as u64 > EDGE_CAP
        || reverse.edge.capacity() as u64 > EDGE_CAP
    {
        return Err(ProjectionStop::Cap {
            cap: Cap::Edge,
            stage: "input-capacity",
            extra_units: 0,
        });
    }
    let start = budget.used;
    let mut meter = ProjectionMeter {
        budget,
        extra_units: 0,
        baseline_scan_units: 0,
    };
    // One priced fill per vertex, with no prior zero-fill: decode, deficit,
    // direct write and core predicate are one specified metadata visit.
    let mut s = reserve::<u8>(n, "deficit-allocation", meter.extra_units)?;
    let mut core_states = 0u64;
    for v in 0..n {
        meter.extra(1, "deficit-build")?;
        let value = deficit(b.decode(v), k) as u8;
        if value == 0 {
            core_states += 1;
        }
        s.push(value);
    }
    if replace_fold && core_states > 32767 {
        return Err(ProjectionStop::Overflow("flag-lane-bound"));
    }
    if core_states > LANE_MAX {
        return Err(ProjectionStop::Overflow("core-lane-bound"));
    }
    // Same two DFS traversals and baseline charges as frozen cyclic().
    let mut seen = vec![false; n];
    let mut finish = Vec::with_capacity(n);
    let mut dfs_stack_peak_capacity = 0usize;
    for root in 0..n {
        meter.baseline(1, "forward-root")?;
        if seen[root] {
            continue;
        }
        seen[root] = true;
        let mut stack = vec![(root, 0usize)];
        dfs_stack_peak_capacity = dfs_stack_peak_capacity.max(stack.capacity());
        while let Some((v, i)) = stack.pop() {
            let ns = g.neighbors(v);
            if i == ns.len() {
                finish.push(v);
                continue;
            }
            meter.baseline(1, "forward-edge")?;
            stack.push((v, i + 1));
            let w = ns[i] as usize;
            if !seen[w] {
                seen[w] = true;
                stack.push((w, 0));
            }
            dfs_stack_peak_capacity = dfs_stack_peak_capacity.max(stack.capacity());
        }
    }
    let mut ids = vec![usize::MAX; n];
    let mut sizes: Vec<i32> = Vec::new();
    let mut reverse_stack_peak_capacity = 0usize;
    for &root in finish.iter().rev() {
        meter.baseline(1, "reverse-root")?;
        if ids[root] != usize::MAX {
            continue;
        }
        let id = sizes.len();
        let mut count = 0;
        ids[root] = id;
        let mut stack = vec![root];
        reverse_stack_peak_capacity = reverse_stack_peak_capacity.max(stack.capacity());
        while let Some(v) = stack.pop() {
            count += 1;
            for &w in &reverse.edge[reverse.offset[v]..reverse.offset[v + 1]] {
                meter.baseline(1, "reverse-edge")?;
                let w = w as usize;
                if ids[w] == usize::MAX {
                    ids[w] = id;
                    stack.push(w);
                }
                reverse_stack_peak_capacity = reverse_stack_peak_capacity.max(stack.capacity());
            }
        }
        sizes.push(count);
    }
    let finish_capacity = finish.capacity();
    let sizes_capacity = sizes.capacity();
    let seen_capacity = seen.capacity();
    drop(seen);
    let before_alloc = meter.budget.used;
    // Fresh reservation occurs strictly after releasing the old finish allocation.
    let mut core = if fresh {
        drop(finish);
        meter.extra(1, "fresh-list-attempt")?;
        if inject_alloc { return Err(ProjectionStop::Invalid("injected-fresh-list-allocation")); }
        reserve::<usize>(core_states as usize, "fresh-list-allocation", meter.extra_units)?
    } else {
        finish.clear();
        finish
    };
    meter.extra(1, "core-list-guard")?;
    let cap = core.capacity();
    if cap < core_states as usize || cap > cap_limit {
        return Err(ProjectionStop::Invalid("core-list-capacity-refusal"));
    }
    let after_guard = meter.budget.used;
    let overhead = 3 + u64::from(fresh); // guard, two explicit releases, optional attempt
    // No reverse DFS or reverse reader remains after this point.
    let original_reverse_capacity = (reverse.offset.capacity(), reverse.edge.capacity());
    meter.extra(n as u64, "packed-init")?;
    let mut arms = reserve::<u64>(n, "packed-allocation", meter.extra_units)?;
    arms.resize(n, 0);
    let (mut q, mut p, mut a, mut ec, mut seen_core) = (0usize, 0u64, 0u64, 0u64, 0u64);
    for v in 0..n {
        meter.final_scan("cyclic-vertex")?;
        if s[v] == 0 {
            meter.extra(1, "handoff-append")?;
            core.push(v);
            seen_core += 1;
        }
        meter.extra(1, "projection-offset")?;
        reverse.offset[v] = q;
        let before = ec;
        for i in g.offset[v]..g.offset[v + 1] {
            meter.final_scan("cyclic-edge")?;
            let w = g.edge[i] as usize;
            if ids[v] != ids[w] {
                continue;
            }
            ec += 1;
            let x = g.coefficient[i];
            if x == 0 || u32::from(x) >= 1u32 << k {
                return Err(ProjectionStop::Invalid("coefficient"));
            }
            let r =
                x.trailing_zeros() as i32 + i32::from(s[w]) - i32::from(s[v]) - i32::from(s[w] > 0);
            if r < 0 {
                return Err(ProjectionStop::Invalid("negative-slack"));
            }
            if (s[v] == 0) != (s[w] == 0) && r < (k - 1) as i32 {
                let (j, l) = if s[v] == 0 {
                    (w, r as usize)
                } else {
                    (v, 2 + r as usize)
                };
                meter.extra(1, "arm-increment")?;
                increment(&mut arms[j], l)?;
                p += 1;
            } else if k == 3 && s[v] > 0 && s[w] > 0 && r == 0 {
                meter.extra(1, "projection-destination")?;
                if q >= reverse.edge.len() {
                    return Err(ProjectionStop::Invalid("projection-length"));
                }
                reverse.edge[q] = g.edge[i];
                q += 1;
            }
        }
        let looped = ec != before;
        // Retains the original sizes-based cyclic criterion and checks its
        // equivalence to existence of a same-SCC outgoing edge.
        if sizes[ids[v]] > 1 || looped {
            a += 1;
        }
        assert_eq!(sizes[ids[v]] > 1 || looped, looped);
    }
    if core_states != seen_core {
        return Err(ProjectionStop::Invalid("core-count"));
    }
    let before_terminal = meter.budget.used;
    meter.extra(1, "terminal-offset")?;
    reverse.offset[n] = q;
    let boundary = meter.budget.used;
    assert_eq!(core.capacity(), cap);
    let raw = RawCore { ids, sizes, s, core };
    // Unmetered test-only snapshots and oracle: never a production validation pass.
    let snapshot = (raw.ids.clone(), raw.sizes.clone());
    let packed = match raw.pack(&mut meter, m) {
        Ok(packed) => packed,
        Err((stop, raw)) => {
            assert_eq!((&raw.ids, &raw.sizes), (&snapshot.0, &snapshot.1));
            assert_eq!(meter.budget.used, boundary);
            return Err(stop);
        }
    };
    verify_oracle(g, &snapshot.0, &snapshot.1, &packed);
    let admitted = meter.budget.used;
    // Stable Vec payload only: excludes test snapshots, allocator transients and external storage.
    let common = 8*(g.offset.capacity()+reverse.offset.capacity()) + 4*(g.edge.capacity()+reverse.edge.capacity()) + g.coefficient.capacity()+packed.s.capacity()+8*packed.ids.capacity()+4*sizes_capacity;
    let final_payload = common + 8*arms.capacity()+8*cap;
    let endpoint_payload = common + seen_capacity + 8*finish_capacity;
    let receipt = Receipt { before_terminal, boundary, admitted, k: packed.k, before_alloc, after_guard, cap, finish: finish_capacity, seen: seen_capacity, final_payload, endpoint_payload };
    meter.extra(2, "core-metadata-release")?;
    let PackedCore { ids, s, core, sizes, k: _ } = packed;
    drop(core);
    drop(sizes);
    drop(snapshot);
    let (mut w1, mut w2, mut h) = (0u64, 0u64, 0u64);
    let mut active = 0usize;
    let read_lane = |word, i| {
        let value = lane(word, i);
        if replace_fold && (i == 0 || i == 2) { value & 32767 } else { value }
    };
    // Test-only, unmetered, out-of-place oracle snapshot. It is not part of
    // the proposed production schedule or its memory/cost certificate.
    #[cfg(test)]
    let oracle = if replace_fold {
        let mut offsets = vec![0usize];
        let mut edges = Vec::new();
        let mut flags = vec![0u64; n];
        for v in 0..n {
            for &w in &reverse.edge[reverse.offset[v]..reverse.offset[v + 1]] {
                if lane(arms[v], 0) > 0 && lane(arms[w as usize], 2) > 0 {
                    edges.push(w);
                    flags[v] |= 1u64 << 15;
                    flags[w as usize] |= 1u64 << 47;
                }
            }
            offsets.push(edges.len());
        }
        Some((offsets, edges, flags, arms.clone()))
    } else { None };
    for v in 0..n {
        meter.extra(1, "vertex-fold")?;
        let word = arms[v];
        if word != 0 {
            h += 1;
            meter.extra(1, "w1-term")?;
            w1 = checked_sum(w1, checked_product(read_lane(word, 0), read_lane(word, 2))?)?;
            if k == 3 {
                meter.extra(2, "w1-term")?;
                w1 = checked_sum(
                    w1,
                    checked_sum(
                        checked_product(read_lane(word, 1), read_lane(word, 2))?,
                        checked_product(read_lane(word, 0), read_lane(word, 3))?,
                    )?,
                )?;
            }
        }
        // Save original row boundaries before overwriting the offset.
        let (lo, hi) = (reverse.offset[v], reverse.offset[v + 1]);
        if replace_fold {
            meter.extra(1, "active-offset")?;
            reverse.offset[v] = active;
        }
        for i in lo..hi {
            meter.extra(1, "projected-edge-visit")?;
            let w = reverse.edge[i] as usize;
            let (b0, c0) = (read_lane(word, 0), read_lane(arms[w], 2));
            if replace_fold {
                meter.extra(1, "active-predicate")?;
                if b0 == 0 || c0 == 0 { continue; }
                meter.extra(1, "w2-term")?;
                w2 = checked_sum(w2, checked_product(b0, c0)?)?;
                meter.extra(4, "active-retain")?;
                assert!(active <= i);
                reverse.edge[active] = w as u32;
                arms[v] |= 1u64 << 15;
                arms[w] |= 1u64 << 47;
                active += 1;
            } else {
                meter.extra(1, "w2-term")?;
                w2 = checked_sum(w2, checked_product(b0, c0)?)?;
            }
        }
    }
    if replace_fold {
        meter.extra(1, "active-terminal")?;
        reverse.offset[n] = active;
    }
    #[cfg(test)]
    if let Some((offsets, edges, flags, original)) = oracle {
        assert_eq!(reverse.offset, offsets);
        assert_eq!(&reverse.edge[..active], edges.as_slice());
        for v in 0..n { assert_eq!(arms[v], original[v] | flags[v]); }
    }
    let q = q as u64;
    let terms = if k == 3 { 3 } else { 1 };
    let delta = if replace_fold { n as u64 + 1 + 5 * active as u64 } else { 0 };
    assert_eq!(meter.extra_units, 4 * n as u64 + 1 + p + 3 * q + terms * h + delta + (9 + m) * core_states + 2 + overhead);
    assert_eq!(meter.baseline_scan_units, (n + e) as u64);
    assert_eq!(
        meter.budget.used - start - meter.extra_units,
        3 * (n + e) as u64
    );
    assert!(p + q <= ec && h <= a);
    assert!(meter.extra_units <= 4 * n as u64 + 1 + 3 * a + 3 * ec + delta + (9 + m) * core_states + 2 + overhead);
    assert_eq!(
        original_reverse_capacity,
        (reverse.offset.capacity(), reverse.edge.capacity())
    );
    let packed_payload_bytes = arms
        .capacity()
        .checked_mul(std::mem::size_of::<u64>())
        .ok_or(ProjectionStop::Overflow("packed-bytes"))?;
    let added_payload_bytes = packed_payload_bytes
        .checked_add(s.capacity())
        .ok_or(ProjectionStop::Overflow("added-bytes"))?;
    Ok((ProjectionCounts {
        w1,
        w2,
        p,
        q,
        cyclic_vertices: a,
        cyclic_edges: ec,
        nonzero_words: h,
        core_states,
        extra_units: meter.extra_units,
        baseline_scan_units: meter.baseline_scan_units,
        baseline_scc_units: 3 * (n + e) as u64,
        packed_capacity: arms.capacity(),
        deficit_capacity: s.capacity(),
        forward_offset_capacity: g.offset.capacity(),
        forward_edge_capacity: g.edge.capacity(),
        coefficient_capacity: g.coefficient.capacity(),
        reverse_offset_capacity: reverse.offset.capacity(),
        reverse_edge_capacity: reverse.edge.capacity(),
        ids_capacity: ids.capacity(),
        packed_payload_bytes,
        added_payload_bytes,
        dfs_stack_peak_capacity,
        reverse_stack_peak_capacity,
        sizes_capacity,
        finish_capacity,
    }, active as u64, receipt))
}

fn fixture(p: &Poly, limit: u64, m: u64, fresh: bool, inject: bool, cap: usize) -> (Result<(ProjectionCounts,u64,Receipt),ProjectionStop>,u64) {
    let b = Box4::new(p).unwrap();
    assert!(b.size() <= 128);
    let r = Residues::new(&b, 4);
    let mut budget = Budget::new();
    let d = quotient_distances(p, &b, &r, 3, &mut budget).unwrap();
    let cls = classes(p, &b, &r, 3, &d, &mut budget).unwrap();
    let (g, reverse) = graph_from_classes(&b, &r, &cls, &mut budget).unwrap();
    budget.limit = limit;
    let result = handoff_project(&g,reverse,&b,3,&mut budget,true,m,fresh,inject,cap);
    (result,budget.used)
}
#[test]
fn matched_fresh_retained_capacity_and_refusals() {
    let mut supports = Vec::new();
    for mask in 1u32..64 {
        supports.push((0u16..6).filter(|&i| mask & (1u32 << i) != 0)
            .map(|i| [i,0,0,0]).collect::<Vec<_>>());
    }
    supports.push(vec![[3,2,0,0],[4,3,0,0],[5,2,0,0]]);
    let mut guard_witnesses = 0;
    for (id,support) in supports.iter().enumerate() {
        let p = power(poly(support),3).unwrap();
        for m in [1u64,2] {
            let (rr,ru) = fixture(&p,PAIR_CAP,m,false,false,usize::MAX);
            let (fr,fu) = fixture(&p,PAIR_CAP,m,true,false,usize::MAX);
            let (r,ra,rt) = rr.unwrap();
            let (f,fa,ft) = fr.unwrap();
            assert_eq!(fu,ru+1);
            assert_eq!(f.extra_units,r.extra_units+1);
            assert_eq!((f.w1,f.w2,f.p,f.q,f.cyclic_vertices,f.cyclic_edges,f.nonzero_words,f.core_states,fa,ft.k),
                       (r.w1,r.w2,r.p,r.q,r.cyclic_vertices,r.cyclic_edges,r.nonzero_words,r.core_states,ra,rt.k));
            assert_eq!(rt.cap,rt.finish);
            assert!(ft.cap>=f.core_states as usize);
            assert_eq!(ft.before_alloc,rt.before_alloc);
            assert_eq!(ft.after_guard,ft.before_alloc+2);
            assert_eq!(rt.after_guard,rt.before_alloc+1);
            assert_eq!(ft.boundary,ft.before_terminal+1);
            assert_eq!(ft.admitted,ft.boundary+(8+m)*f.core_states+2);
            // Compare each receipt to its own capacities; do not assume exact reserve or matched allocator capacities.
            for (v,t) in [(&r,&rt),(&f,&ft)] {
                let common = 8*(v.forward_offset_capacity+v.reverse_offset_capacity)+4*(v.forward_edge_capacity+v.reverse_edge_capacity)+v.coefficient_capacity+v.deficit_capacity+8*v.ids_capacity+4*v.sizes_capacity;
                assert_eq!(t.final_payload,common+8*v.packed_capacity+8*t.cap);
                assert_eq!(t.endpoint_payload,common+t.seen+8*t.finish);
                if t.seen+8*t.finish>=8*v.packed_capacity+8*t.cap {
                    assert!(t.final_payload<=t.endpoint_payload);
                }
            }
            let stop = |limit,inject,cap,stage,spent| {
                let (result,used)=fixture(&p,limit,m,true,inject,cap);
                match result { Ok(_) => panic!("unexpected success"), Err(e)=>assert_eq!(e.stage(),stage) }
                assert_eq!(used,spent);
            };
            stop(ft.before_alloc,false,usize::MAX,"fresh-list-attempt",ft.before_alloc);
            stop(PAIR_CAP,true,usize::MAX,"injected-fresh-list-allocation",ft.before_alloc+1);
            stop(ft.before_alloc+1,false,usize::MAX,"core-list-guard",ft.before_alloc+1);
            if f.core_states>0 {
                stop(PAIR_CAP,false,0,"core-list-capacity-refusal",ft.after_guard);
                guard_witnesses+=1;
            }
            stop(ft.admitted+1,false,usize::MAX,"core-metadata-release",ft.admitted);
            stop(fu-1,false,usize::MAX,"active-terminal",fu-1);
            let (exact,spent)=fixture(&p,fu,m,true,false,usize::MAX);
            assert!(exact.is_ok());
            assert_eq!(spent,fu);
            println!("fixture={id} m={m} core={} retained_cap={} fresh_cap={} retained_final={} fresh_final={} fresh_endpoint={} used={fu}",f.core_states,rt.cap,ft.cap,rt.final_payload,ft.final_payload,ft.endpoint_payload);
        }
    }
    assert_eq!(supports.len(),64);
    assert!(guard_witnesses>0);
}
}
