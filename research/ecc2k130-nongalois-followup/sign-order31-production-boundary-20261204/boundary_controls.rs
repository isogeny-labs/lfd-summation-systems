// Test-only hook in a scratch copy of actual_carry.rs, never frozen production.
#[cfg(test)]
mod boundary_controls {
    use super::*;
    use std::sync::atomic::{AtomicUsize, Ordering};
    static MIXED: AtomicUsize = AtomicUsize::new(0);
    static NO_CORE: AtomicUsize = AtomicUsize::new(0);
    const MASK: usize = (1 << 18) - 1;

    pub(super) fn at_boundary(g: &Graph, reverse: &Reverse, s: &[u8],
        ids: &mut [usize], sizes: &mut [i32], arms: &[u64],
        core: &[u32], p: u64, q: usize, a: u64, ec: u64) {
        let n = ids.len();
        assert!(n <= 128 && usize::BITS >= 33);
        let raw = ids.to_vec();
        let original_sizes = sizes.to_vec();
        let expected: Vec<u32> = (0..n).filter(|&v| s[v] == 0).map(|v| v as u32).collect();
        assert_eq!(core, expected.as_slice());
        let mut reach = vec![vec![false; n]; n];
        for v in 0..n {
            reach[v][v] = true;
            for &w in g.neighbors(v) { reach[v][w as usize] = true; }
        }
        for h in 0..n { for v in 0..n {
            if reach[v][h] { for w in 0..n {
                let bit = reach[h][w]; reach[v][w] |= bit;
            } }
        } }
        let same = |v: usize, w: usize| reach[v][w] && reach[w][v];
        let mut ref_arms = vec![[0u64;4];n];
        let mut offsets = vec![0usize];
        let mut edges = Vec::new();
        let (mut rp,mut ra,mut re) = (0u64,0u64,0u64);
        for v in 0..n {
            assert_eq!(original_sizes[raw[v]],(0..n).filter(|&w|same(v,w)).count() as i32);
            for w in 0..n { assert_eq!(raw[v]==raw[w],same(v,w)); }
            let before = re;
            for i in g.offset[v]..g.offset[v+1] {
                let w = g.edge[i] as usize;
                if !same(v,w) { continue; }
                re += 1;
                let x = u32::from(g.coefficient[i]);
                let slack = x.trailing_zeros() as i32 + i32::from(s[w])
                    - i32::from(s[v]) - i32::from(s[w]>0);
                assert!(slack>=0);
                match (s[v]==0,s[w]==0) {
                    (true,false) if slack<2 => {ref_arms[w][slack as usize]+=1;rp+=1;},
                    (false,true) if slack<2 => {ref_arms[v][2+slack as usize]+=1;rp+=1;},
                    (false,false) if slack==0 => edges.push(w as u32),
                    _=>(),
                }
            }
            ra += u64::from(re!=before);
            offsets.push(edges.len());
        }
        assert_eq!((p,q,a,ec),(rp,edges.len(),ra,re));
        assert_eq!(reverse.offset.as_slice(),offsets.as_slice());
        assert_eq!(&reverse.edge[..q],edges.as_slice());
        for v in 0..n { for l in 0..4 {assert_eq!(lane(arms[v],l),ref_arms[v][l]);} }

        // Actual destructive assignment after last raw read.
        for &u in core {
            let u=u as usize; let i=ids[u];
            let j=if sizes[i]>0 {0} else {-sizes[i]};
            assert!(i<200_000 && (0..32_767).contains(&j));
            ids[u]=i|((j as usize)<<18); sizes[i]=-(j+1);
        }
        for v in 0..n {
            assert_eq!(ids[v]&MASK,raw[v]);
            if s[v]==0 {
                assert_eq!(ids[v]>>18,(0..v).filter(|&w|s[w]==0&&same(v,w)).count());
            } else {assert_eq!(ids[v],raw[v]);}
        }
        let mut zero=0usize;
        for (i,&size) in sizes.iter().enumerate() {
            let count=core.iter().filter(|&&u|raw[u as usize]==i).count();
            if count==0 {assert_eq!(size,original_sizes[i]);zero+=1;}
            else {assert_eq!(size,-(count as i32));}
        }
        let mut mixed=0usize;
        for v in 0..n { for &w in g.neighbors(v) {
            let w=w as usize;
            assert_eq!((ids[v]&MASK)==(ids[w]&MASK),same(v,w));
            if s[v]==0&&s[w]==0&&same(v,w)&&v!=w {
                assert_ne!(ids[v],ids[w]);mixed+=1;
            }
        } }
        MIXED.fetch_add(mixed,Ordering::Relaxed);
        NO_CORE.fetch_add(zero,Ordering::Relaxed);
        println!("boundary states={n} core={} mixed_rank_edges={mixed} no_core_scc={zero}",core.len());
    }

    #[test]
    fn actual_boundary_matched() {
        MIXED.store(0,Ordering::Relaxed);NO_CORE.store(0,Ordering::Relaxed);
        let mut supports=Vec::new();
        for mask in 1u32..64 {
            supports.push((0u16..6).filter(|&i|mask&(1u32<<i)!=0)
                .map(|i|[i,0,0,0]).collect::<Vec<_>>());
        }
        supports.push(vec![[3,2,0,0],[4,3,0,0],[5,2,0,0]]);
        for support in supports {
            let p=power(poly(&support),3).unwrap();
            let b=Box4::new(&p).unwrap();assert!(b.size()<=128);
            let r=Residues::new(&b,4);let mut build=Budget::new();
            let d=quotient_distances(&p,&b,&r,3,&mut build).unwrap();
            let cls=classes(&p,&b,&r,3,&d,&mut build).unwrap();
            let (g,reverse)=graph_from_classes(&b,&r,&cls,&mut build).unwrap();
            let mut old_meter=Budget::new();
            let (old,_)=cyclic_project_mode(&g,reverse,&b,3,&mut old_meter,false).unwrap();
            let (g,reverse)=graph_from_classes(&b,&r,&cls,&mut build).unwrap();
            let mut new_meter=Budget::new();
            let (new,active)=cyclic_project_mode(&g,reverse,&b,3,&mut new_meter,true).unwrap();
            assert_eq!((old.w1,old.w2,old.p,old.q,old.core_states,old.cyclic_vertices,old.cyclic_edges),
                (new.w1,new.w2,new.p,new.q,new.core_states,new.cyclic_vertices,new.cyclic_edges));
            assert_eq!(new_meter.used,old_meter.used+b.size()+1+5*active);
        }
        assert!(MIXED.load(Ordering::Relaxed)>0,"no actual mixed-rank edge witness");
        assert!(NO_CORE.load(Ordering::Relaxed)>0,"no actual no-core SCC witness");
    }
}
