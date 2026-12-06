//! Two-coordinate scratch qualification; no frozen-row interface.
//! Fixed 16-vertex hull, canonical input support, logical graph counters only.
//! Not a complete resource meter; oracle, support normalization and output unpriced.
type Point = [u64; 2];
const MAX: usize = 16;
#[derive(Debug, Clone, Copy, PartialEq, Eq)]
enum Stop { Overflow, HullCap, Noncanonical, SlotCap }
#[derive(Debug, Default, Clone, Copy, PartialEq, Eq)]
struct Meter { slots: usize, edges: usize, outer: usize, push: usize,
    pop: usize, finish_write: usize, finish_read: usize, components: usize }
#[derive(Debug, Clone, Copy, Default)]
struct Frame { v: usize, next: usize }
#[derive(Debug, PartialEq, Eq)]
struct ResultRow { n: usize, k: usize, partition: [u16; MAX],
    forward: [u16; MAX], reverse: [u16; MAX], meter: Meter }

fn hull(lo: Point, hi: Point) -> Result<[usize; 2], Stop> {
    let mut w = [0; 2];
    for j in 0..2 {
        let width = hi[j].checked_sub(lo[j]).and_then(|x| x.checked_add(1))
            .ok_or(Stop::Overflow)?;
        w[j] = usize::try_from(width).map_err(|_| Stop::Overflow)?;
    }
    let n = w[0].checked_mul(w[1]).ok_or(Stop::Overflow)?;
    if n > MAX { return Err(Stop::HullCap); }
    Ok(w)
}
fn vertices(s: &[Point]) -> Result<Vec<Point>, Stop> {
    if s.windows(2).any(|w| w[0] >= w[1]) { return Err(Stop::Noncanonical); }
    if s.is_empty() { return Ok(Vec::new()); }
    let (mut lo, mut hi) = (s[0], s[0]);
    for a in s {
        for j in 0..2 { lo[j] = lo[j].min(a[j]); hi[j] = hi[j].max(a[j]); }
    }
    let w = hull(lo, hi)?;
    let mut v = Vec::new();
    for i in 0..w[0] {
        for j in 0..w[1] { v.push([lo[0]+i as u64, lo[1]+j as u64]); }
    }
    Ok(v)
}
// Widened arithmetic avoids overflow and reverse underflow. Linear lookup is
// intentional scratch scaffolding, not the mixed-radix production schedule.
fn neighbor(v: &[Point], c: Point, a: Point, reverse: bool) -> Option<usize> {
    let mut out = [0; 2];
    for j in 0..2 {
        let (x,y) = (u128::from(c[j]), u128::from(a[j]));
        let z = if reverse { (2*x).checked_sub(y)? } else {
            let t = x+y; if t%2 != 0 { return None; } t/2
        };
        out[j] = u64::try_from(z).ok()?;
    }
    v.iter().position(|x| *x == out)
}
fn bit(i: usize) -> u16 { 1u16 << i }
fn run(s: &[Point], slot_cap: usize) -> Result<ResultRow, (Stop, Meter)> {
    let mut m = Meter::default();
    let v = vertices(s).map_err(|e| (e,m))?;
    let n = v.len();
    let mut rows = [[0u16;MAX];2];
    let mut finish = [0usize;MAX];
    let mut f_len = 0;
    let mut partition = [0u16;MAX];
    let mut k = 0;
    for pass in 0..2 {
        let mut seen = 0u16;
        for outer in 0..n {
            m.outer += 1;
            let root = if pass == 0 { outer } else {
                m.finish_read += 1; finish[n-1-outer]
            };
            if seen & bit(root) != 0 { continue; }
            let mut stack = [Frame::default();MAX];
            stack[0] = Frame{v:root,next:0};
            let mut depth = 1;
            let mut members = bit(root);
            seen |= members; m.push += 1;
            while depth != 0 {
                let frame = &mut stack[depth-1];
                let current = frame.v;
                if frame.next == s.len() {
                    depth -= 1; m.pop += 1;
                    if pass == 0 { finish[f_len] = current; f_len += 1; m.finish_write += 1; }
                    continue;
                }
                if m.slots == slot_cap { return Err((Stop::SlotCap,m)); }
                m.slots += 1;
                let a = s[frame.next]; frame.next += 1;
                if let Some(next) = neighbor(&v,v[current],a,pass==1) {
                    m.edges += 1; rows[pass][current] |= bit(next);
                    if seen & bit(next) == 0 {
                        seen |= bit(next); members |= bit(next);
                        stack[depth] = Frame{v:next,next:0};
                        depth += 1; m.push += 1;
                    }
                }
            }
            if pass == 1 {
                m.components += 1;
                let size = members.count_ones() as usize;
                for (i, entry) in partition.iter_mut().enumerate().take(n) {
                    if members & bit(i) != 0 { *entry = members; }
                }
                if size > 1 || rows[1][root] & bit(root) != 0 { k=k.max(size); }
            }
        }
    }
    Ok(ResultRow{n,k,partition,forward:rows[0],reverse:rows[1],meter:m})
}
// Independent dense all-pairs predicate. Does not call the neighbor routine.
fn dense(v: &[Point], s: &[Point]) -> [u16;MAX] {
    let mut rows = [0;MAX];
    for (i,c) in v.iter().enumerate() {
        for (j,d) in v.iter().enumerate() {
            let exists = s.iter().any(|a| (0..2).all(|q|
                2*u128::from(d[q]) == u128::from(c[q])+u128::from(a[q])));
            if exists { rows[i] |= bit(j); }
        }
    }
    rows
}
fn reach_partition(n: usize, rows: &[u16;MAX]) -> ([u16;MAX], usize) {
    let mut reach = *rows;
    for (i,r) in reach.iter_mut().enumerate().take(n) { *r |= bit(i); }
    for j in 0..n {
        let rj = reach[j];
        for ri in reach.iter_mut().take(n) { if *ri & bit(j) != 0 { *ri |= rj; } }
    }
    let mut part = [0;MAX]; let mut k=0;
    for i in 0..n {
        for j in 0..n {
            if reach[i]&bit(j)!=0 && reach[j]&bit(i)!=0 { part[i] |= bit(j); }
        }
        let sz=part[i].count_ones() as usize;
        if sz>1 || rows[i]&bit(i)!=0 { k=k.max(sz); }
    }
    (part,k)
}
// Division-free polynomial determinant by subset-permutation expansion in F2[T].
// A bit at index i denotes T^i. n<=16 so no polynomial overflow.
fn determinant(n: usize, rows: &[u16;MAX]) -> u32 {
    let mut dp=vec![0u32;1usize<<n]; dp[0]=1;
    for mask in 0..((1usize<<n)-1) {
        let i=mask.count_ones() as usize;
        let val=dp[mask];
        for j in 0..n {
            if mask&(1<<j)!=0 { continue; }
            let mut x=0;
            if i==j { x^=val; }
            if rows[i]&bit(j)!=0 { x^=val<<1; }
            dp[mask|(1<<j)]^=x;
        }
    }
    dp[(1usize<<n)-1]
}
// Block product uses the implicit traversal's partition. The dense full
// determinant and hand expectation remain independent of that partition.
fn block_product(g: &ResultRow) -> u32 {
    let mut seen=0u16;
    let mut product=1u32;
    for root in 0..g.n {
        if seen&bit(root)!=0 { continue; }
        let members=g.partition[root];
        assert_ne!(members,0);
        seen |= members;
        let ids: Vec<usize>=(0..g.n).filter(|&i| members&bit(i)!=0).collect();
        let mut local=[0u16;MAX];
        for (i,&u) in ids.iter().enumerate() {
            for (j,&v) in ids.iter().enumerate() {
                if g.forward[u]&bit(v)!=0 { local[i] |= bit(j); }
            }
        }
        let block=determinant(ids.len(),&local);
        let mut result=0;
        for j in 0..=ids.len() { if block&(1u32<<j)!=0 { result ^= product<<j; } }
        product=result;
    }
    product
}
fn multiply(a: &[Point], b: &[Point]) -> Vec<Point> {
    // Only used to prepare tiny fixed test inputs, not a qualified meter.
    let mut out=Vec::new();
    for x in a { for y in b {
        let z=[x[0].checked_add(y[0]).unwrap(),x[1].checked_add(y[1]).unwrap()];
        if let Some(i)=out.iter().position(|a| *a==z) { out.remove(i); } else { out.push(z); }
    }}
    out.sort_unstable(); out
}
#[test]
fn matched_six() {
    let square=multiply(&[[0,1],[1,0]],&[[0,1],[1,0]]);
    assert_eq!(square,vec![[0,2],[2,0]]);
    let product=multiply(&[[0,0],[1,0]],&[[0,0],[0,1]]);
    let fixtures: [(Vec<Point>,usize,usize,usize,u32);6] = [
        (vec![],0,0,0,1), (vec![[0,0]],1,1,2,3),
        (vec![[2,3]],1,1,2,3), (square,9,1,36,5),
        (product,4,1,32,17), (vec![[0,0],[1,1],[3,3]],16,2,96,27)
    ];
    for (s,n,k,slots,poly) in fixtures {
        let got=run(&s,slots).unwrap();
        let v=vertices(&s).unwrap();
        let a=dense(&v,&s);
        let (part,kk)=reach_partition(n,&a);
        assert_eq!((got.n,got.k,got.partition),(n,kk,part));
        assert_eq!(kk,k); assert_eq!(got.forward,a);
        for (i,row) in a.iter().enumerate().take(n) {
            for j in 0..n { assert_eq!(row&bit(j)!=0,got.reverse[j]&bit(i)!=0); }
        }
        assert_eq!(determinant(n,&a),poly);
        assert_eq!(block_product(&got),poly);
        let m=got.meter;
        assert_eq!(m.slots,slots); assert_eq!(slots,2*n*s.len());
        assert_eq!(m.edges,2*a.iter().map(|r|r.count_ones() as usize).sum::<usize>());
        assert_eq!((m.outer,m.push,m.pop,m.finish_write,m.finish_read),(2*n,2*n,2*n,n,n));
        assert_eq!(m.components,(0..n).filter(|i| part[*i].trailing_zeros() as usize==*i).count());
        if slots>0 { let e=run(&s,slots-1).unwrap_err();
            assert_eq!((e.0,e.1.slots),(Stop::SlotCap,slots-1)); }
    }
}
#[test]
fn boundaries() {
    assert_eq!(hull([0,0],[u64::MAX,0]),Err(Stop::Overflow));
    assert_eq!(hull([0,0],[4,4]),Err(Stop::HullCap));
    assert_eq!(hull([0,0],[u64::MAX-1,1]),Err(Stop::Overflow));
    assert_eq!(run(&[[1,1],[1,1]],100).unwrap_err().0,Stop::Noncanonical);
    let s=[[0,0],[1,1],[3,3]];
    let v=vertices(&s).unwrap();
    assert_eq!(neighbor(&v,[0,0],[3,3],true),None);
    assert_eq!(run(&s,95).unwrap_err().1.slots,95);
    assert_eq!(run(&s,96).unwrap().meter.slots,96);
    let max=[[u64::MAX,u64::MAX]];
    assert_eq!(run(&max,2).unwrap().k,1);
}
