//! Bounded, valuation-aware carry support preflight. No high-degree traces.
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
    #[cfg(test)]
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
fn main() {
    let args: Vec<_> = std::env::args().collect();
    assert_eq!(
        args.len(),
        2,
        "Usage: valuation_preflight <baseline-census.csv>"
    );
    let rows = baseline(&args[1]);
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
