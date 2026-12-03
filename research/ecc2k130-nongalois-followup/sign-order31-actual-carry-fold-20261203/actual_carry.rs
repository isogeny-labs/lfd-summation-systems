//! Bounded packed count-only production integration. No high-degree traces.
//! This file retains the frozen valuation preflight with source SHA256
//! 2ffb2314d437d36d5edbc7d8b8bc1c6d2264865240006dbaa8a74b8f755b80eb.
//! Additions: production coordinate decoding, a separate fused SCC projection,
//! pinned predecessor comparison and controls. Archived sources are unchanged.
//!
//! Polynomial equations and the carry-box convention are copied from frozen
//! predecessor preflight.rs, SHA256
//! 86691a3c0eeb1c7858a01e95ed81d19fc5a68a28d4dc344dec18d61afb2366fd.
//! The residue filter preserves every individually nonzero closed-walk term;
//! its retained graph is a safe upper bound, not exact nonzero trace support.
use std::collections::BTreeMap;

type Exp = [u16; 4];
type Poly = BTreeMap<Exp, u32>;
const PAIR_CAP: u64 = 20_000_000;
const EDGE_CAP: u64 = 2_000_000;
const STATE_CAP: u64 = 200_000;

fn one() -> Poly {
    BTreeMap::from([([0; 4], 1)])
}
fn poly(es: &[Exp]) -> Poly {
    es.iter().map(|&e| (e, 1)).collect()
}
fn mul(a: &Poly, b: &Poly, mask: u32) -> Option<Poly> {
    if (a.len() as u64) * (b.len() as u64) > PAIR_CAP {
        return None;
    }
    let mut c = Poly::new();
    for (e, v) in a {
        for (f, w) in b {
            let g = std::array::from_fn(|i| e[i] + f[i]);
            let n = (c.get(&g).copied().unwrap_or(0) + v * w) & mask;
            if n == 0 {
                c.remove(&g);
            } else {
                c.insert(g, n);
            }
        }
    }
    Some(c)
}
fn power(mut p: Poly, k: u32) -> Option<Poly> {
    for _ in 1..k {
        p = mul(&p, &p, (1 << k) - 1)?;
    }
    Some(p)
}
fn restrict(p: &Poly, z: u32) -> Poly {
    p.iter()
        .filter(|(e, _)| (0..4).all(|i| z & (1 << i) == 0 || e[i] == 0))
        .map(|(&e, &v)| (e, v))
        .collect()
}
fn equations() -> [Poly; 3] {
    [
        poly(&[[0, 2, 0, 0], [1, 1, 0, 0], [3, 0, 0, 0], [0, 0, 0, 0]]),
        poly(&[
            [0, 0, 5, 0],
            [0, 0, 4, 0],
            [0, 0, 2, 0],
            [1, 1, 0, 0],
            [1, 0, 0, 0],
            [0, 1, 0, 0],
        ]),
        poly(&[
            [0, 0, 0, 2],
            [0, 0, 6, 1],
            [0, 0, 4, 1],
            [0, 0, 0, 1],
            [0, 0, 12, 0],
            [0, 0, 10, 0],
            [0, 0, 9, 0],
            [0, 0, 7, 0],
            [0, 0, 6, 0],
            [0, 0, 4, 0],
            [0, 0, 1, 0],
        ]),
    ]
}

#[derive(Clone, Debug)]
struct Box4 {
    lo: Exp,
    hi: Exp,
    span: [usize; 4],
}
impl Box4 {
    fn bounds(lo: Exp, hi: Exp) -> Self {
        assert!((0..4).all(|i| lo[i] <= hi[i]));
        Self {
            lo,
            hi,
            span: std::array::from_fn(|i| (hi[i] - lo[i] + 1) as usize),
        }
    }
    fn new(p: &Poly) -> Option<Self> {
        if p.is_empty() {
            return None;
        }
        Some(Self::bounds(
            std::array::from_fn(|i| p.keys().map(|e| e[i]).min().unwrap()),
            std::array::from_fn(|i| p.keys().map(|e| e[i]).max().unwrap()),
        ))
    }
    fn size(&self) -> u64 {
        self.span.iter().map(|&x| x as u64).product()
    }
    fn decode(&self, mut n: usize) -> Exp {
        std::array::from_fn(|i| {
            let x = n % self.span[i];
            n /= self.span[i];
            self.lo[i] + x as u16
        })
    }
    fn encode(&self, e: Exp) -> usize {
        assert!((0..4).all(|i| self.lo[i] <= e[i] && e[i] <= self.hi[i]));
        let mut n = 0;
        for i in (0..4).rev() {
            n = n * self.span[i] + (e[i] - self.lo[i]) as usize;
        }
        n
    }
    fn edge_count(&self, p: &Poly) -> u64 {
        p.keys()
            .map(|e| {
                (0..4)
                    .map(|i| {
                        let first = self.lo[i] + ((self.lo[i] ^ e[i]) & 1);
                        if first > self.hi[i] {
                            0
                        } else {
                            1 + ((self.hi[i] - first) / 2) as u64
                        }
                    })
                    .product::<u64>()
            })
            .sum()
    }
    fn dest(&self, c: Exp, e: Exp) -> Option<usize> {
        if (0..4).any(|i| (c[i] ^ e[i]) & 1 != 0) {
            return None;
        }
        let d = std::array::from_fn(|i| (c[i] + e[i]) / 2);
        Some(self.encode(d))
    }
}

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Cap {
    Work,
    Edge,
    State,
}
impl Cap {
    fn label(self) -> &'static str {
        match self {
            Self::Work => "work_cap",
            Self::Edge => "edge_cap",
            Self::State => "state_cap",
        }
    }
}
struct Budget {
    used: u64,
    limit: u64,
}
impl Budget {
    fn new() -> Self {
        Self {
            used: 0,
            limit: PAIR_CAP,
        }
    }
    fn charge(&mut self, n: u64) -> Result<(), Cap> {
        if n > self.limit - self.used {
            return Err(Cap::Work);
        }
        self.used += n;
        Ok(())
    }
}

// Coordinates fixed by the polynomial hull remain fixed in the quotient.
// Every other coordinate has q residue possibilities.
struct Residues {
    q: u16,
    axes: Vec<usize>,
    fixed: Exp,
    n: usize,
}
impl Residues {
    fn new(b: &Box4, q: u16) -> Self {
        let axes: Vec<_> = (0..4).filter(|&i| b.lo[i] != b.hi[i]).collect();
        let n = (q as usize).pow(axes.len() as u32);
        Self {
            q,
            axes,
            fixed: b.lo.map(|c| c % q),
            n,
        }
    }
    fn encode(&self, c: Exp) -> usize {
        let mut result = 0;
        for &i in self.axes.iter().rev() {
            result = result * self.q as usize + (c[i] % self.q) as usize;
        }
        result
    }
    fn decode(&self, mut n: usize) -> Exp {
        let mut c = self.fixed;
        for &i in &self.axes {
            c[i] = (n % self.q as usize) as u16;
            n /= self.q as usize;
        }
        c
    }
    fn source_class(&self, b: &Box4, e: Exp, mut n: usize) -> Exp {
        // Enumerate source residues modulo 2q with the parity of e.
        let mut c = b.lo.map(|x| x % (2 * self.q));
        for &i in &self.axes {
            c[i] = (e[i] & 1) + 2 * (n % self.q as usize) as u16;
            n /= self.q as usize;
        }
        c
    }
}
fn deficit(c: Exp, k: u32) -> i32 {
    let order = c.iter().map(|x| x.trailing_zeros()).min().unwrap();
    (k - 1).saturating_sub(order) as i32
}
fn coefficient_lattice(p: &Poly, k: u32) -> bool {
    p.iter().all(|(e, &a)| {
        a != 0 && a < (1 << k) && {
            let step = 1u16 << (k - 1).saturating_sub(a.trailing_zeros());
            e.iter().all(|&v| v % step == 0)
        }
    })
}

fn quotient_distances(
    p: &Poly,
    b: &Box4,
    r: &Residues,
    k: u32,
    budget: &mut Budget,
) -> Result<Vec<u8>, Cap> {
    let infinity = k as u8;
    let mut min_digit = vec![infinity; r.n];
    for (&e, &a) in p {
        budget.charge(1)?;
        let index = r.encode(e);
        // Minimum, never coefficient summation: quotient cancellation would
        // make this cease to be a lower bound on real return costs.
        min_digit[index] = min_digit[index].min(a.trailing_zeros() as u8);
    }
    let mut distances = vec![infinity; r.n * r.n];
    for c in 0..r.n {
        for d in 0..r.n {
            budget.charge(1)?;
            let cs = r.decode(c);
            let ds = r.decode(d);
            let e = std::array::from_fn(|i| (2 * ds[i] + r.q - cs[i]) % r.q);
            let v = min_digit[r.encode(e)];
            distances[c * r.n + d] = v;
            if v < infinity {
                assert!(
                    v as i32 >= i32::from(deficit(ds, k) > 0) + deficit(cs, k) - deficit(ds, k)
                );
            }
        }
    }
    // Empty return paths are essential even for distinct real vertices with
    // the same residue. Ghost paths can only weaken this safe filter.
    for c in 0..r.n {
        distances[c * r.n + c] = 0;
    }
    for via in 0..r.n {
        for c in 0..r.n {
            let left = distances[c * r.n + via];
            if left >= infinity {
                continue;
            }
            for d in 0..r.n {
                budget.charge(1)?;
                let candidate = left + distances[via * r.n + d];
                let at = c * r.n + d;
                if candidate < distances[at] {
                    distances[at] = candidate;
                }
            }
        }
    }
    assert_eq!(r.fixed, b.lo.map(|c| c % r.q));
    Ok(distances)
}

#[derive(Clone)]
struct Class {
    first: Exp,
    counts: [u16; 4],
    e: Exp,
    coefficient: u8,
}
impl Class {
    fn size(&self) -> u64 {
        self.counts.iter().map(|&n| n as u64).product()
    }
    fn visit<F: FnMut(usize, usize, u8)>(
        &self,
        b: &Box4,
        step: u16,
        budget: &mut Budget,
        mut f: F,
    ) -> Result<(), Cap> {
        for mut code in 0..self.size() {
            budget.charge(1)?;
            let c = std::array::from_fn(|i| {
                let digit = code % self.counts[i] as u64;
                code /= self.counts[i] as u64;
                self.first[i] + step * digit as u16
            });
            let d = b.dest(c, self.e).expect("Class parity must be integral");
            f(b.encode(c), d, self.coefficient);
        }
        Ok(())
    }
}
struct Classes {
    entries: Vec<Class>,
    edges: u64,
}
fn classes(
    p: &Poly,
    b: &Box4,
    r: &Residues,
    k: u32,
    distances: &[u8],
    budget: &mut Budget,
) -> Result<Classes, Cap> {
    let step = 2 * r.q;
    let mut entries = Vec::new();
    let mut edges = 0u64;
    for (&e, &coefficient) in p {
        let cost = coefficient.trailing_zeros() as u8;
        for code in 0..r.n {
            budget.charge(1)?;
            let c = r.source_class(b, e, code);
            let first = std::array::from_fn(|i| b.lo[i] + (c[i] + step - b.lo[i] % step) % step);
            if (0..4).any(|i| first[i] > b.hi[i]) {
                continue;
            }
            let destination = std::array::from_fn(|i| ((c[i] + e[i]) / 2) % r.q);
            let from = r.encode(c);
            let to = r.encode(destination);
            if cost + distances[to * r.n + from] >= k as u8 {
                continue;
            }
            let counts = std::array::from_fn(|i| 1 + (b.hi[i] - first[i]) / step);
            let entry = Class {
                first,
                counts,
                e,
                coefficient: coefficient as u8,
            };
            edges += entry.size();
            // Class count <= actual candidate edges: this bounds its memory
            // too. Stop rather than materializing an over-cap graph.
            if edges > EDGE_CAP {
                return Err(Cap::Edge);
            }
            entries.push(entry);
        }
    }
    Ok(Classes { entries, edges })
}

struct Graph {
    offset: Vec<usize>,
    edge: Vec<u32>,
    coefficient: Vec<u8>,
}
impl Graph {
    fn neighbors(&self, v: usize) -> &[u32] {
        &self.edge[self.offset[v]..self.offset[v + 1]]
    }
}
struct Reverse {
    offset: Vec<usize>,
    edge: Vec<u32>,
}
fn graph_from_classes(
    b: &Box4,
    r: &Residues,
    classes: &Classes,
    budget: &mut Budget,
) -> Result<(Graph, Reverse), Cap> {
    if b.size() > STATE_CAP {
        return Err(Cap::State);
    }
    if classes.edges > EDGE_CAP {
        return Err(Cap::Edge);
    }
    let n = b.size() as usize;
    let mut outdegree = vec![0usize; n];
    let mut indegree = vec![0usize; n];
    for class in &classes.entries {
        class.visit(b, 2 * r.q, budget, |v, w, _| {
            outdegree[v] += 1;
            indegree[w] += 1;
        })?;
    }
    let mut offset = vec![0usize; n + 1];
    let mut rev_offset = vec![0usize; n + 1];
    for v in 0..n {
        offset[v + 1] = offset[v] + outdegree[v];
        rev_offset[v + 1] = rev_offset[v] + indegree[v];
    }
    assert_eq!(offset[n] as u64, classes.edges);
    let mut edge = vec![0u32; classes.edges as usize];
    let mut coefficient = vec![0u8; classes.edges as usize];
    let mut rev_edge = vec![0u32; classes.edges as usize];
    let mut cursor = offset[..n].to_vec();
    let mut rev_cursor = rev_offset[..n].to_vec();
    for class in &classes.entries {
        class.visit(b, 2 * r.q, budget, |v, w, a| {
            edge[cursor[v]] = w as u32;
            coefficient[cursor[v]] = a;
            cursor[v] += 1;
            rev_edge[rev_cursor[w]] = v as u32;
            rev_cursor[w] += 1;
        })?;
    }
    Ok((
        Graph {
            offset,
            edge,
            coefficient,
        },
        Reverse {
            offset: rev_offset,
            edge: rev_edge,
        },
    ))
}
fn cyclic(g: &Graph, r: &Reverse, budget: &mut Budget) -> Result<(usize, usize), Cap> {
    let n = g.offset.len() - 1;
    let mut seen = vec![false; n];
    let mut finish = Vec::with_capacity(n);
    for root in 0..n {
        budget.charge(1)?;
        if seen[root] {
            continue;
        }
        seen[root] = true;
        let mut stack = vec![(root, 0usize)];
        while let Some((v, i)) = stack.pop() {
            let ns = g.neighbors(v);
            if i == ns.len() {
                finish.push(v);
                continue;
            }
            budget.charge(1)?;
            stack.push((v, i + 1));
            let w = ns[i] as usize;
            if !seen[w] {
                seen[w] = true;
                stack.push((w, 0));
            }
        }
    }
    let mut ids = vec![usize::MAX; n];
    let mut sizes = Vec::new();
    for &root in finish.iter().rev() {
        budget.charge(1)?;
        if ids[root] != usize::MAX {
            continue;
        }
        let id = sizes.len();
        let mut count = 0;
        ids[root] = id;
        let mut stack = vec![root];
        while let Some(v) = stack.pop() {
            count += 1;
            for &w in &r.edge[r.offset[v]..r.offset[v + 1]] {
                budget.charge(1)?;
                let w = w as usize;
                if ids[w] == usize::MAX {
                    ids[w] = id;
                    stack.push(w);
                }
            }
        }
        sizes.push(count);
    }
    let mut vertices = 0;
    let mut edges = 0;
    for v in 0..n {
        budget.charge(1)?;
        let mut looped = false;
        for &w in g.neighbors(v) {
            budget.charge(1)?;
            if ids[v] == ids[w as usize] {
                edges += 1;
                looped = true;
            }
        }
        if sizes[ids[v]] > 1 || looped {
            vertices += 1;
        }
    }
    Ok((vertices, edges))
}

#[derive(Clone, Copy, Default)]
struct Core {
    states: u64,
    vertices: usize,
    edges: usize,
}
fn core_cells(core: Result<Core, Cap>) -> [String; 3] {
    match core {
        Ok(core) => [
            core.states.to_string(),
            core.vertices.to_string(),
            core.edges.to_string(),
        ],
        Err(_) => std::array::from_fn(|_| "NA".to_owned()),
    }
}
fn odd_core(p: &Poly, b: &Box4, k: u32, budget: &mut Budget) -> Result<Core, Cap> {
    let q = 1u16 << (k - 1);
    let odd: Poly = p
        .iter()
        .filter(|(_, a)| **a & 1 != 0)
        .map(|(&e, _)| {
            assert!(e.iter().all(|&x| x % q == 0));
            (e.map(|x| x / q), 1)
        })
        .collect();
    if odd.is_empty() {
        return Ok(Core::default());
    }
    let cb = Box4::bounds(b.lo.map(|x| x.div_ceil(q)), b.hi.map(|x| x / q));
    if cb.size() > STATE_CAP {
        return Err(Cap::State);
    }
    let edges = cb.edge_count(&odd);
    if edges > EDGE_CAP {
        return Err(Cap::Edge);
    }
    let mut entries = Vec::new();
    // q=1 in the scaled odd-core graph: parity classes modulo 2.
    for (&e, _) in &odd {
        budget.charge(1)?;
        let first = std::array::from_fn(|i| cb.lo[i] + ((cb.lo[i] ^ e[i]) & 1));
        if (0..4).any(|i| first[i] > cb.hi[i]) {
            continue;
        }
        entries.push(Class {
            first,
            counts: std::array::from_fn(|i| 1 + (cb.hi[i] - first[i]) / 2),
            e,
            coefficient: 1,
        });
    }
    let classes = Classes { entries, edges };
    let residues = Residues::new(&cb, 1);
    let (g, reverse) = graph_from_classes(&cb, &residues, &classes, budget)?;
    let (vertices, edges) = cyclic(&g, &reverse, budget)?;
    Ok(Core {
        states: cb.size(),
        vertices,
        edges,
    })
}

#[derive(Clone)]
struct Baseline {
    support: u64,
    states: u64,
    edges: u64,
    bytes: u64,
    vertices: Option<u64>,
    cyclic_edges: Option<u64>,
    status: String,
}
fn baseline(path: &str) -> BTreeMap<(u32, u32, u32), Baseline> {
    let text = std::fs::read_to_string(path).expect("Read frozen baseline CSV");
    let mut lines = text.lines();
    assert_eq!(
        lines.next(),
        Some(
            "k,zero_mask,subset,support,states,edges,csr_bytes,cyclic_vertices,cyclic_edges,status"
        )
    );
    let mut rows = BTreeMap::new();
    for line in lines {
        let f: Vec<_> = line.split(',').collect();
        assert_eq!(f.len(), 10);
        let key = (
            f[0].parse().unwrap(),
            f[1].parse().unwrap(),
            f[2].parse().unwrap(),
        );
        let row = Baseline {
            support: f[3].parse().unwrap(),
            states: f[4].parse().unwrap(),
            edges: f[5].parse().unwrap(),
            bytes: f[6].parse().unwrap(),
            vertices: f[7].parse().ok(),
            cyclic_edges: f[8].parse().ok(),
            status: f[9].to_owned(),
        };
        assert!(rows.insert(key, row).is_none());
    }
    assert_eq!(rows.len(), 256);
    for k in [2, 3] {
        for z in 0..16 {
            for j in 0..8 {
                assert!(rows.contains_key(&(k, z, j)));
            }
        }
    }
    assert_eq!(rows.values().filter(|r| r.status == "ok").count(), 208);
    assert_eq!(rows.values().filter(|r| r.status == "zero").count(), 44);
    assert_eq!(rows.values().filter(|r| r.status == "graph_cap").count(), 4);
    rows
}
fn report(k: u32, z: u32, j: u32, p: &Poly, old: &Baseline) {
    assert_eq!(p.len() as u64, old.support);
    let Some(b) = Box4::new(p) else {
        assert_eq!((old.states, old.edges, old.bytes), (0, 0, 0));
        assert_eq!(old.status, "zero");
        println!("{k},{z},{j},0,0,0,zero,0,0,0,0,0,0,0,0,0,zero");
        return;
    };
    assert!(coefficient_lattice(p, k));
    let raw_edges = b.edge_count(p);
    assert_eq!(
        (b.size(), raw_edges, 16 * (b.size() + 1) + 8 * raw_edges),
        (old.states, old.edges, old.bytes)
    );
    let mut budget = Budget::new();
    let core = odd_core(p, &b, k, &mut budget);
    let mut filtered_edges = None;
    let mut filtered_vertices = None;
    let mut filtered_cyclic_edges = None;
    let residues = Residues::new(&b, 1 << (k - 1));
    let result = (|| -> Result<(), Cap> {
        if b.size() > STATE_CAP {
            return Err(Cap::State);
        }
        core?;
        let distances = quotient_distances(p, &b, &residues, k, &mut budget)?;
        let candidate = classes(p, &b, &residues, k, &distances, &mut budget)?;
        filtered_edges = Some(candidate.edges);
        let (graph, reverse) = graph_from_classes(&b, &residues, &candidate, &mut budget)?;
        // Valuations are retained; no quotient coefficient cancellation occurs.
        assert_eq!(graph.coefficient.len(), graph.edge.len());
        let (vertices, edges) = cyclic(&graph, &reverse, &mut budget)?;
        if let (Some(v), Some(e)) = (old.vertices, old.cyclic_edges) {
            assert!(vertices as u64 <= v && edges as u64 <= e);
        }
        filtered_vertices = Some(vertices as u64);
        filtered_cyclic_edges = Some(edges as u64);
        Ok(())
    })();
    let cv = core_cells(core);
    let cell = |v: Option<u64>| v.map(|x| x.to_string()).unwrap_or_else(|| "NA".to_owned());
    let bytes = filtered_edges.map(|e| 16 * (b.size() + 1) + 9 * e);
    let status = result.map(|_| "ok").unwrap_or_else(Cap::label);
    println!(
        "{k},{z},{j},{},{},{},{},{},{},{},{},{},{},{},{},{},{status}",
        p.len(),
        b.size(),
        raw_edges,
        old.status,
        residues.n,
        cv[0],
        cv[1],
        cv[2],
        cell(filtered_edges),
        cell(bytes),
        cell(filtered_vertices),
        cell(filtered_cyclic_edges),
        budget.used
    );
}
fn legacy_main(path: &str) {
    let rows = baseline(path);
    println!("k,zero_mask,subset,support,states,raw_edges,baseline_status,residue_states,odd_core_states,odd_core_cyclic_vertices,odd_core_cyclic_edges,filtered_edges,filtered_csr_bytes,filtered_cyclic_vertices,filtered_cyclic_edges,work_units,status");
    let eq = equations();
    for k in [2, 3] {
        for z in 0..16 {
            let powers: Vec<_> = eq.iter().map(|f| power(restrict(f, z), k)).collect();
            for j in 0..8 {
                let mut p = Some(one());
                for i in 0..3 {
                    if j & (1 << i) != 0 {
                        p = match (p.as_ref(), powers[i].as_ref()) {
                            (Some(a), Some(b)) => mul(a, b, (1 << k) - 1),
                            _ => None,
                        };
                    }
                }
                let p = p.expect("Frozen polynomial pair cap must remain satisfied");
                report(k, z, j, &p, &rows[&(k, z, j)]);
            }
        }
    }
    eprintln!("baseline metadata matched: 256 rows, 208 uncensored nonzero, 44 zero, 4 originally graph-censored");
}

#[cfg(test)]
mod tests {
    use super::*;
    fn x(e: u16) -> Exp {
        [e, 0, 0, 0]
    }
    fn dense(p: &Poly, b: &Box4) -> Vec<Vec<u32>> {
        let n = b.size() as usize;
        let mut matrix = vec![vec![0; n]; n];
        for (v, row) in matrix.iter_mut().enumerate() {
            for (&e, &a) in p {
                if let Some(w) = b.dest(b.decode(v), e) {
                    row[w] = a;
                }
            }
        }
        matrix
    }
    fn filtered(p: &Poly, b: &Box4, k: u32) -> (Vec<Vec<u32>>, u64) {
        let mut budget = Budget::new();
        let r = Residues::new(b, 1 << (k - 1));
        let distances = quotient_distances(p, b, &r, k, &mut budget).unwrap();
        let cls = classes(p, b, &r, k, &distances, &mut budget).unwrap();
        let (g, _) = graph_from_classes(b, &r, &cls, &mut budget).unwrap();
        let n = b.size() as usize;
        let mut matrix = vec![vec![0; n]; n];
        for (v, row) in matrix.iter_mut().enumerate() {
            for index in g.offset[v]..g.offset[v + 1] {
                assert_eq!(row[g.edge[index] as usize], 0);
                row[g.edge[index] as usize] = g.coefficient[index] as u32;
            }
        }
        (matrix, cls.edges)
    }
    fn traces(matrix: &[Vec<u32>], k: u32, lengths: usize) -> Vec<u32> {
        let n = matrix.len();
        let mask = (1 << k) - 1;
        let mut current = vec![vec![0; n]; n];
        for (i, row) in current.iter_mut().enumerate() {
            row[i] = 1;
        }
        let mut result = Vec::new();
        for _ in 0..lengths {
            let mut next = vec![vec![0; n]; n];
            for i in 0..n {
                for (j, row) in matrix.iter().enumerate() {
                    for (h, &value) in row.iter().enumerate() {
                        next[i][h] = (next[i][h] + current[i][j] * value) & mask;
                    }
                }
            }
            result.push((0..n).map(|i| next[i][i]).sum::<u32>() & mask);
            current = next;
        }
        result
    }
    #[test]
    fn frozen_equations_and_coefficient_lattice() {
        assert_eq!(equations().map(|p| p.len()), [4, 6, 11]);
        for k in [2, 3] {
            for mask in 1..32 {
                let support: Vec<_> = (0..5).filter(|i| mask & (1 << i) != 0).map(x).collect();
                assert!(coefficient_lattice(&power(poly(&support), k).unwrap(), k));
            }
        }
    }
    #[test]
    fn quotient_filter_matches_brute_entries_and_small_traces() {
        for k in [2, 3] {
            for mask in 1..32 {
                let support: Vec<_> = (0..5).filter(|i| mask & (1 << i) != 0).map(x).collect();
                let p = power(poly(&support), k).unwrap();
                let b = Box4::new(&p).unwrap();
                let original = dense(&p, &b);
                let (kept, count) = filtered(&p, &b, k);
                assert_eq!(
                    count,
                    kept.iter().flatten().filter(|&&a| a != 0).count() as u64
                );
                assert_eq!(
                    traces(&original, k, 6),
                    traces(&kept, k, 6),
                    "k={k}, support={mask}"
                );
                let r = Residues::new(&b, 1 << (k - 1));
                let d = quotient_distances(&p, &b, &r, k, &mut Budget::new()).unwrap();
                for v in 0..original.len() {
                    for w in 0..original.len() {
                        let a = original[v][w];
                        if a == 0 {
                            assert_eq!(kept[v][w], 0);
                            continue;
                        }
                        let allow = a.trailing_zeros()
                            + (d[r.encode(b.decode(w)) * r.n + r.encode(b.decode(v))] as u32)
                            < k;
                        assert_eq!(kept[v][w], if allow { a } else { 0 });
                    }
                }
            }
        }
    }
    #[test]
    fn positive_cost_offcore_loop_and_excursion_are_retained() {
        let p = power(poly(&[x(0), x(1)]), 3).unwrap();
        let b = Box4::new(&p).unwrap();
        let (matrix, _) = filtered(&p, &b, 3);
        assert_eq!(matrix[2][2], 6); // cost-one noncore self-loop.
        assert_eq!(matrix[2][1], 1);
        assert_eq!(matrix[1][2], 4); // cost-two excursion.
                                     // Retained nonzero walk products need not yield a nonzero trace:
                                     // all diagonal coefficients sum to 16, hence zero modulo 8.
        assert_eq!(traces(&matrix, 3, 1)[0], 0);
    }
    #[test]
    fn translated_and_two_dimensional_parity_classes() {
        for k in [2, 3] {
            let p = power(poly(&[[3, 2, 0, 0], [4, 3, 0, 0], [5, 2, 0, 0]]), k).unwrap();
            let b = Box4::new(&p).unwrap();
            let (kept, _) = filtered(&p, &b, k);
            assert_eq!(traces(&dense(&p, &b), k, 4), traces(&kept, k, 4));
        }
    }
    #[test]
    fn odd_core_matches_full_odd_support_cycles() {
        for k in [2, 3] {
            let p = power(poly(&[x(0), x(1), x(3)]), k).unwrap();
            let b = Box4::new(&p).unwrap();
            let core = odd_core(&p, &b, k, &mut Budget::new()).unwrap();
            let odd: Poly = p
                .iter()
                .filter(|(_, a)| **a & 1 != 0)
                .map(|(&e, _)| (e, 1))
                .collect();
            let full = dense(&odd, &b);
            let mut reachable: Vec<Vec<bool>> = full
                .iter()
                .map(|row| row.iter().map(|&a| a != 0).collect())
                .collect();
            for via in 0..full.len() {
                for v in 0..full.len() {
                    for w in 0..full.len() {
                        reachable[v][w] |= reachable[v][via] && reachable[via][w];
                    }
                }
            }
            let vertices = (0..full.len()).filter(|&v| reachable[v][v]).count();
            let edges = (0..full.len())
                .map(|v| {
                    (0..full.len())
                        .filter(|&w| full[v][w] != 0 && reachable[w][v])
                        .count()
                })
                .sum::<usize>();
            assert_eq!((core.vertices, core.edges), (vertices, edges));
            for v in 0..full.len() {
                if reachable[v][v] {
                    assert_eq!(deficit(b.decode(v), k), 0);
                }
            }
        }
    }
    #[test]
    fn budget_and_allocation_guards_fail_closed() {
        let mut budget = Budget {
            used: 19,
            limit: 20,
        };
        assert_eq!(budget.charge(1), Ok(()));
        assert_eq!(budget.charge(1), Err(Cap::Work));
        assert_eq!(budget.used, 20);
        let b = Box4::bounds([0; 4], [200, 200, 5, 0]);
        let r = Residues::new(&b, 2);
        let classes = Classes {
            entries: vec![],
            edges: 0,
        };
        assert!(matches!(
            graph_from_classes(&b, &r, &classes, &mut Budget::new()),
            Err(Cap::State)
        ));
        let b = Box4::bounds([0; 4], [0; 4]);
        let r = Residues::new(&b, 2);
        let classes = Classes {
            entries: vec![],
            edges: EDGE_CAP + 1,
        };
        assert!(matches!(
            graph_from_classes(&b, &r, &classes, &mut Budget::new()),
            Err(Cap::Edge)
        ));
    }
    #[test]
    fn capped_odd_core_output_remains_unknown_not_zero() {
        let p = power(poly(&[x(0), x(1)]), 3).unwrap();
        let b = Box4::new(&p).unwrap();
        let mut exhausted = Budget { used: 0, limit: 0 };
        let result = odd_core(&p, &b, 3, &mut exhausted);
        assert!(matches!(result, Err(Cap::Work)));
        assert_eq!(core_cells(result), ["NA", "NA", "NA"]);
        for cap in [Cap::Work, Cap::Edge, Cap::State] {
            assert_eq!(core_cells(Err(cap)), ["NA", "NA", "NA"]);
        }
        // A successfully computed empty core is genuinely zero, not unknown.
        assert_eq!(core_cells(Ok(Core::default())), ["0", "0", "0"]);
        assert_eq!(
            core_cells(Ok(Core {
                states: 3,
                vertices: 2,
                edges: 4
            })),
            ["3", "2", "4"]
        );
    }
}

// Production additions. No change to the frozen graph construction above.
const LANE_MAX: u64 = 65_535;
#[derive(Debug, PartialEq, Eq)]
enum ProjectionStop {
    Cap {
        cap: Cap,
        stage: &'static str,
        extra_units: u64,
    },
    Invalid(&'static str),
    Overflow(&'static str),
    Allocation(&'static str),
}
impl ProjectionStop {
    fn label(&self) -> &'static str {
        match self {
            Self::Cap { cap, .. } => cap.label(),
            Self::Invalid(_) => "invalid",
            Self::Overflow(_) => "overflow",
            Self::Allocation(_) => "allocation",
        }
    }
    fn stage(&self) -> &'static str {
        match self {
            Self::Cap { stage, .. }
            | Self::Invalid(stage)
            | Self::Overflow(stage)
            | Self::Allocation(stage) => stage,
        }
    }
}
#[derive(Debug, PartialEq, Eq)]
struct ProjectionCounts {
    w1: u64,
    w2: u64,
    p: u64,
    q: u64,
    cyclic_vertices: u64,
    cyclic_edges: u64,
    nonzero_words: u64,
    core_states: u64,
    extra_units: u64,
    baseline_scan_units: u64,
    baseline_scc_units: u64,
    packed_capacity: usize,
    deficit_capacity: usize,
    forward_offset_capacity: usize,
    forward_edge_capacity: usize,
    coefficient_capacity: usize,
    reverse_offset_capacity: usize,
    reverse_edge_capacity: usize,
    ids_capacity: usize,
    packed_payload_bytes: usize,
    added_payload_bytes: usize,
    dfs_stack_peak_capacity: usize,
    reverse_stack_peak_capacity: usize,
    sizes_capacity: usize,
    finish_capacity: usize,
}
struct ProjectionMeter<'a> {
    budget: &'a mut Budget,
    extra_units: u64,
    baseline_scan_units: u64,
}
impl ProjectionMeter<'_> {
    fn baseline(&mut self, n: u64, stage: &'static str) -> Result<(), ProjectionStop> {
        self.budget.charge(n).map_err(|cap| ProjectionStop::Cap {
            cap,
            stage,
            extra_units: self.extra_units,
        })
    }
    fn extra(&mut self, n: u64, stage: &'static str) -> Result<(), ProjectionStop> {
        self.baseline(n, stage)?;
        self.extra_units = self
            .extra_units
            .checked_add(n)
            .ok_or(ProjectionStop::Overflow("extra-counter"))?;
        Ok(())
    }
    fn final_scan(&mut self, stage: &'static str) -> Result<(), ProjectionStop> {
        self.baseline(1, stage)?;
        self.baseline_scan_units += 1;
        Ok(())
    }
}
fn checked_sum(a: u64, b: u64) -> Result<u64, ProjectionStop> {
    a.checked_add(b)
        .ok_or(ProjectionStop::Overflow("count-sum"))
}
fn checked_product(a: u64, b: u64) -> Result<u64, ProjectionStop> {
    a.checked_mul(b)
        .ok_or(ProjectionStop::Overflow("count-product"))
}
fn lane(word: u64, index: usize) -> u64 {
    (word >> (16 * index)) & LANE_MAX
}
fn increment(word: &mut u64, index: usize) -> Result<(), ProjectionStop> {
    if index >= 4 {
        return Err(ProjectionStop::Invalid("lane-index"));
    }
    if lane(*word, index) == LANE_MAX {
        return Err(ProjectionStop::Overflow("lane"));
    }
    *word = checked_sum(*word, 1u64 << (16 * index))?;
    Ok(())
}
fn reserve<T>(n: usize, stage: &'static str, extra_units: u64) -> Result<Vec<T>, ProjectionStop> {
    let mut values = Vec::new();
    values
        .try_reserve_exact(n)
        .map_err(|_| ProjectionStop::Allocation(stage))?;
    if values.capacity() as u64 > STATE_CAP {
        return Err(ProjectionStop::Cap {
            cap: Cap::State,
            stage,
            extra_units,
        });
    }
    Ok(values)
}
// The caller constructed unique aggregated carry edges by the frozen class
// partition and has checked coefficient_lattice. Independent controls verify
// this precondition by direct coefficient lookup, outside production counting.
// CSR offsets, neighbor indices and reverse edges are trusted output of that
// constructor; this helper is not an arbitrary malformed-CSR validator.
// The returned reverse allocation is consumed here; no caller can reuse stale
// reverse entries. Overwriting starts only after the full reverse DFS finishes.
fn cyclic_project(
    g: &Graph, reverse: Reverse, b: &Box4, k: u32, budget: &mut Budget,
) -> Result<ProjectionCounts, ProjectionStop> {
    cyclic_project_mode(g, reverse, b, k, budget, false).map(|(counts, _)| counts)
}

// New mode is exercised only by the small fixture tests. The archived
// production executable is unchanged; no frozen panel is admitted here.
fn cyclic_project_mode(
    g: &Graph,
    mut reverse: Reverse,
    b: &Box4,
    k: u32,
    budget: &mut Budget,
    replace_fold: bool,
) -> Result<(ProjectionCounts, u64), ProjectionStop> {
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
    let mut sizes = Vec::new();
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
    drop(seen);
    drop(finish);
    // No reverse DFS or reverse reader remains after this point.
    let original_reverse_capacity = (reverse.offset.capacity(), reverse.edge.capacity());
    meter.extra(n as u64, "packed-init")?;
    let mut arms = reserve::<u64>(n, "packed-allocation", meter.extra_units)?;
    arms.resize(n, 0);
    let (mut q, mut p, mut a, mut ec, mut seen_core) = (0usize, 0u64, 0u64, 0u64, 0u64);
    for v in 0..n {
        meter.final_scan("cyclic-vertex")?;
        if s[v] == 0 {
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
    meter.extra(1, "terminal-offset")?;
    reverse.offset[n] = q;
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
    assert_eq!(meter.extra_units, 4 * n as u64 + 1 + p + 3 * q + terms * h + delta);
    assert_eq!(meter.baseline_scan_units, (n + e) as u64);
    assert_eq!(
        meter.budget.used - start - meter.extra_units,
        3 * (n + e) as u64
    );
    assert!(p + q <= ec && h <= a);
    assert!(meter.extra_units <= 4 * n as u64 + 1 + 3 * a + 3 * ec + delta);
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
    }, active as u64))
}

#[derive(Debug)]
struct ValuationRow {
    states: u64,
    filtered_edges: u64,
    cyclic_vertices: u64,
    cyclic_edges: u64,
    core: [u64; 3],
    work: u64,
    status: String,
}
fn valuation_rows(path: &str) -> BTreeMap<(u32, u32, u32), ValuationRow> {
    let text = std::fs::read_to_string(path).expect("Read frozen valuation CSV");
    let mut lines = text.lines();
    assert_eq!(lines.next(), Some("k,zero_mask,subset,support,states,raw_edges,baseline_status,residue_states,odd_core_states,odd_core_cyclic_vertices,odd_core_cyclic_edges,filtered_edges,filtered_csr_bytes,filtered_cyclic_vertices,filtered_cyclic_edges,work_units,status"));
    let mut rows = BTreeMap::new();
    for line in lines {
        let f: Vec<_> = line.split(',').collect();
        assert_eq!(f.len(), 17);
        let key = (
            f[0].parse().unwrap(),
            f[1].parse().unwrap(),
            f[2].parse().unwrap(),
        );
        let row = ValuationRow {
            states: f[4].parse().unwrap(),
            filtered_edges: f[11].parse().unwrap(),
            cyclic_vertices: f[13].parse().unwrap(),
            cyclic_edges: f[14].parse().unwrap(),
            core: [
                f[8].parse().unwrap(),
                f[9].parse().unwrap(),
                f[10].parse().unwrap(),
            ],
            work: f[15].parse().unwrap(),
            status: f[16].to_owned(),
        };
        assert!(rows.insert(key, row).is_none());
    }
    assert_eq!(rows.len(), 256);
    assert_eq!(rows.values().filter(|r| r.status == "ok").count(), 212);
    assert_eq!(rows.values().filter(|r| r.status == "zero").count(), 44);
    rows
}
const PRODUCTION_HEADER: &str = "k,zero_mask,subset,support,states,raw_edges,raw_baseline_status,valuation_status,valuation_work_units,filtered_edges,cyclic_vertices,cyclic_edges,core_states,w1,w2,arm_edges,projected_edges,nonzero_words,baseline_work_units,extra_work_units,work_units,work_headroom,forward_offset_capacity,forward_edge_capacity,coefficient_capacity,reverse_offset_capacity,reverse_edge_capacity,ids_capacity,packed_capacity,deficit_capacity,packed_payload_bytes,added_payload_bytes,dfs_stack_peak_capacity,reverse_stack_peak_capacity,sizes_capacity,finish_capacity,status,stop_stage";
fn production_report(k: u32, z: u32, j: u32, p: &Poly, old: &Baseline, prior: &ValuationRow) {
    assert_eq!(p.len() as u64, old.support);
    let mut row = vec![
        k.to_string(),
        z.to_string(),
        j.to_string(),
        p.len().to_string(),
        old.states.to_string(),
        old.edges.to_string(),
        old.status.clone(),
        prior.status.clone(),
        prior.work.to_string(),
    ];
    let Some(b) = Box4::new(p) else {
        assert_eq!(
            (old.states, old.edges, old.bytes, prior.states, prior.work),
            (0, 0, 0, 0, 0)
        );
        assert_eq!(
            (old.status.as_str(), prior.status.as_str()),
            ("zero", "zero")
        );
        row.extend((9..36).map(|i| {
            if i == 21 {
                PAIR_CAP.to_string()
            } else {
                "0".to_owned()
            }
        }));
        row.extend(["zero".to_owned(), "none".to_owned()]);
        assert_eq!(row.len(), PRODUCTION_HEADER.split(',').count());
        println!("{}", row.join(","));
        return;
    };
    assert_eq!(prior.status, "ok");
    assert!(coefficient_lattice(p, k));
    assert_eq!(
        (
            b.size(),
            b.edge_count(p),
            16 * (b.size() + 1) + 8 * b.edge_count(p)
        ),
        (old.states, old.edges, old.bytes)
    );
    assert_eq!(b.size(), prior.states);
    let mut budget = Budget::new();
    let mut filtered_edges = None;
    let result = (|| -> Result<ProjectionCounts, ProjectionStop> {
        let core = odd_core(p, &b, k, &mut budget).map_err(|cap| ProjectionStop::Cap {
            cap,
            stage: "odd-core",
            extra_units: 0,
        })?;
        assert_eq!(
            [core.states, core.vertices as u64, core.edges as u64],
            prior.core
        );
        let r = Residues::new(&b, 1 << (k - 1));
        let d =
            quotient_distances(p, &b, &r, k, &mut budget).map_err(|cap| ProjectionStop::Cap {
                cap,
                stage: "quotient",
                extra_units: 0,
            })?;
        let classes =
            classes(p, &b, &r, k, &d, &mut budget).map_err(|cap| ProjectionStop::Cap {
                cap,
                stage: "classes",
                extra_units: 0,
            })?;
        filtered_edges = Some(classes.edges);
        assert_eq!(classes.edges, prior.filtered_edges);
        let (g, reverse) = graph_from_classes(&b, &r, &classes, &mut budget).map_err(|cap| {
            ProjectionStop::Cap {
                cap,
                stage: "graph",
                extra_units: 0,
            }
        })?;
        let counts = cyclic_project(&g, reverse, &b, k, &mut budget)?;
        assert_eq!(
            (counts.cyclic_vertices, counts.cyclic_edges),
            (prior.cyclic_vertices, prior.cyclic_edges)
        );
        assert_eq!(budget.used - counts.extra_units, prior.work);
        if let (Some(v), Some(e)) = (old.vertices, old.cyclic_edges) {
            assert!(counts.cyclic_vertices <= v && counts.cyclic_edges <= e);
        }
        Ok(counts)
    })();
    let cell = |x: Option<u64>| x.map(|v| v.to_string()).unwrap_or_else(|| "NA".to_owned());
    row.push(cell(filtered_edges));
    match result {
        Ok(c) => {
            row.extend(
                [
                    c.cyclic_vertices,
                    c.cyclic_edges,
                    c.core_states,
                    c.w1,
                    c.w2,
                    c.p,
                    c.q,
                    c.nonzero_words,
                    budget.used - c.extra_units,
                    c.extra_units,
                    budget.used,
                    budget.limit - budget.used,
                    c.forward_offset_capacity as u64,
                    c.forward_edge_capacity as u64,
                    c.coefficient_capacity as u64,
                    c.reverse_offset_capacity as u64,
                    c.reverse_edge_capacity as u64,
                    c.ids_capacity as u64,
                    c.packed_capacity as u64,
                    c.deficit_capacity as u64,
                    c.packed_payload_bytes as u64,
                    c.added_payload_bytes as u64,
                    c.dfs_stack_peak_capacity as u64,
                    c.reverse_stack_peak_capacity as u64,
                    c.sizes_capacity as u64,
                    c.finish_capacity as u64,
                ]
                .map(|v| v.to_string()),
            );
            row.extend(["ok".to_owned(), "none".to_owned()]);
        }
        Err(err) => {
            row.extend((10..36).map(|_| "NA".to_owned()));
            if let ProjectionStop::Cap { extra_units, .. } = &err {
                row[18] = (budget.used - extra_units).to_string();
                row[19] = extra_units.to_string();
            }
            row[20] = budget.used.to_string();
            row[21] = (budget.limit - budget.used).to_string();
            row.extend([err.label().to_owned(), err.stage().to_owned()]);
        }
    }
    assert_eq!(row.len(), PRODUCTION_HEADER.split(',').count());
    println!("{}", row.join(","));
}
fn main() {
    let args: Vec<_> = std::env::args().collect();
    assert_eq!(args.len(), 3, "Usage: production <baseline-census.csv> <valuation-census.csv>; or production --legacy <baseline-census.csv>");
    if args[1] == "--legacy" {
        legacy_main(&args[2]);
        return;
    }
    let rows = baseline(&args[1]);
    let prior = valuation_rows(&args[2]);
    println!("{PRODUCTION_HEADER}");
    let eq = equations();
    for k in [2, 3] {
        for z in 0..16 {
            let powers: Vec<_> = eq.iter().map(|f| power(restrict(f, z), k)).collect();
            for j in 0..8 {
                let mut p = Some(one());
                for i in 0..3 {
                    if j & (1 << i) != 0 {
                        p = match (p.as_ref(), powers[i].as_ref()) {
                            (Some(a), Some(b)) => mul(a, b, (1 << k) - 1),
                            _ => None,
                        };
                    }
                }
                let p = p.expect("Frozen polynomial pair cap must remain satisfied");
                let key = (k, z, j);
                production_report(k, z, j, &p, &rows[&key], &prior[&key]);
            }
        }
    }
    eprintln!("packed projection panel: 256 frozen keys; predecessor metadata and all completed baseline counters checked; no matrices or traces evaluated");
}

#[cfg(test)]
mod projection_tests {
    use super::*;
    fn run(p: &Poly, k: u32, cap: u64) -> Result<ProjectionCounts, ProjectionStop> {
        let b = Box4::new(p).unwrap();
        let r = Residues::new(&b, 1 << (k - 1));
        let mut build = Budget::new();
        let d = quotient_distances(p, &b, &r, k, &mut build).unwrap();
        let cls = classes(p, &b, &r, k, &d, &mut build).unwrap();
        let (g, reverse) = graph_from_classes(&b, &r, &cls, &mut build).unwrap();
        cyclic_project(
            &g,
            reverse,
            &b,
            k,
            &mut Budget {
                used: 0,
                limit: cap,
            },
        )
    }
    #[test]
    fn exact_projection_charge_and_one_below() {
        for k in [2, 3] {
            for support in [
                vec![[0, 0, 0, 0], [1, 0, 0, 0]],
                vec![[3, 2, 0, 0], [4, 3, 0, 0], [5, 2, 0, 0]],
            ] {
                let p = power(poly(&support), k).unwrap();
                let full = run(&p, k, PAIR_CAP).unwrap();
                let exact = full.extra_units + full.baseline_scc_units;
                assert_eq!(run(&p, k, exact), Ok(full));
                assert!(matches!(
                    run(&p, k, exact - 1),
                    Err(ProjectionStop::Cap { cap: Cap::Work, .. })
                ));
            }
        }
    }
    #[test]
    fn packed_lanes_and_checked_arithmetic() {
        for i in 0..4 {
            let mut word = u64::MAX ^ (1u64 << (16 * i));
            assert_eq!(lane(word, i), 65534);
            assert_eq!(increment(&mut word, i), Ok(()));
            assert_eq!(word, u64::MAX);
            assert_eq!(
                increment(&mut word, i),
                Err(ProjectionStop::Overflow("lane"))
            );
            assert_eq!(word, u64::MAX);
        }
        assert!(matches!(
            increment(&mut 0, 4),
            Err(ProjectionStop::Invalid(_))
        ));
        assert!(matches!(
            checked_sum(u64::MAX, 1),
            Err(ProjectionStop::Overflow(_))
        ));
        assert!(matches!(
            checked_product(u64::MAX, 2),
            Err(ProjectionStop::Overflow(_))
        ));
    }
    #[test]
    fn late_capacity_refusal_preserves_extra_counter() {
        assert_eq!(
            reserve::<u8>((STATE_CAP + 1) as usize, "late-capacity", 37),
            Err(ProjectionStop::Cap {
                cap: Cap::State,
                stage: "late-capacity",
                extra_units: 37
            })
        );
    }
    #[test]
    fn deficit_core_is_full_box_not_cyclic_odd_core() {
        let p = power(poly(&[[0, 0, 0, 0], [1, 0, 0, 0], [3, 0, 0, 0]]), 3).unwrap();
        let b = Box4::new(&p).unwrap();
        let out = run(&p, 3, PAIR_CAP).unwrap();
        let actual = (0..b.size() as usize)
            .filter(|&v| deficit(b.decode(v), 3) == 0)
            .count() as u64;
        assert_eq!(out.core_states, actual);
        assert_eq!(
            out.added_payload_bytes,
            8 * out.packed_capacity + out.deficit_capacity
        );
        assert_eq!(out.packed_capacity, b.size() as usize);
        assert_eq!(out.deficit_capacity, b.size() as usize);
        assert_eq!(out.baseline_scan_units, out.baseline_scc_units / 3);
    }
}

#[cfg(test)]
mod actual_carry_replacement_tests {
    use super::*;

    fn run(p: &Poly, replace: bool, limit: u64)
        -> Result<(ProjectionCounts, u64, u64), ProjectionStop> {
        let b = Box4::new(p).unwrap();
        let r = Residues::new(&b, 4);
        let mut budget = Budget { used: 0, limit };
        // Preserve the complete shared metered prefix. The tiny fixtures
        // are built under the same cap; refusal tests target the final fold.
        let d = quotient_distances(p, &b, &r, 3, &mut budget).unwrap();
        let cls = classes(p, &b, &r, 3, &d, &mut budget).unwrap();
        let (g, reverse) = graph_from_classes(&b, &r, &cls, &mut budget).unwrap();
        let (counts, active) = cyclic_project_mode(&g, reverse, &b, 3, &mut budget, replace)?;
        Ok((counts, active, budget.used))
    }

    #[test]
    fn actual_carry_matched_prefixes() {
        // Explicit deterministic manifest: all nonempty subsets of six
        // exponents on one axis, and the earlier translated two-axis support.
        let mut supports = Vec::new();
        for mask in 1u32..64 {
            supports.push((0u16..6).filter(|&i| mask & (1u32 << i) != 0)
                .map(|i| [i, 0, 0, 0]).collect::<Vec<_>>());
        }
        supports.push(vec![[3,2,0,0],[4,3,0,0],[5,2,0,0]]);
        let mut active_rows = 0;
        let mut inactive_rows = 0;
        let mut mixed_rows = 0;
        for (id, support) in supports.iter().enumerate() {
            let p = power(poly(support), 3).unwrap();
            let (old, _, old_used) = run(&p, false, PAIR_CAP).unwrap();
            let (new, active, new_used) = run(&p, true, PAIR_CAP).unwrap();
            assert!(active <= old.q);
            let delta = Box4::new(&p).unwrap().size() + 1 + 5 * active;
            assert_eq!(new_used, old_used + delta);
            assert_eq!(new.extra_units, old.extra_units + delta);
            assert_eq!((old.w1, old.w2, old.p, old.q, old.nonzero_words,
                        old.core_states, old.cyclic_vertices, old.cyclic_edges,
                        old.baseline_scc_units),
                       (new.w1, new.w2, new.p, new.q, new.nonzero_words,
                        new.core_states, new.cyclic_vertices, new.cyclic_edges,
                        new.baseline_scc_units));
            assert_eq!(run(&p, false, old_used).unwrap().2, old_used);
            assert_eq!(run(&p, true, new_used).unwrap().2, new_used);
            assert!(matches!(run(&p, false, old_used-1),
                Err(ProjectionStop::Cap { cap: Cap::Work, .. })));
            assert!(matches!(run(&p, true, new_used-1),
                Err(ProjectionStop::Cap { cap: Cap::Work, .. })));
            active_rows += usize::from(active > 0);
            inactive_rows += usize::from(active < old.q);
            mixed_rows += usize::from(active > 0 && active < old.q);
            println!("fixture={id} q={} active={active} old={old_used} new={new_used}", old.q);
        }
        println!("coverage active={active_rows} inactive={inactive_rows} mixed={mixed_rows}");
        assert!(mixed_rows > 0, "nonvacuity gate: no mixed actual-carry fixture");
    }
}
