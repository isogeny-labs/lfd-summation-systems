// Test-only scratch instrumentation. The existing production source is unchanged.
// Included inside tail_probe, after the immutable tail_layout.rs.
use super::*;
use std::sync::atomic::{AtomicUsize, Ordering};
static FIT: AtomicUsize = AtomicUsize::new(0);
static REFUSED: AtomicUsize = AtomicUsize::new(0);

pub(super) struct Probe {
    layout: Layout,
    accepted: usize,
    refused: bool,
    compacted: Option<usize>,
}

impl Probe {
    pub(super) fn new(reverse: &Reverse) -> Self {
        let e = reverse.edge.len();
        // A scratch snapshot of the dead reverse array, not a production allocation claim.
        let mut words = Vec::new();
        words.try_reserve_exact(e).expect("scratch reverse allocation");
        words.extend_from_slice(&reverse.edge);
        Self { layout: Layout { words, q: 0, tail: e, used: 0, limit: usize::MAX },
            accepted: 0, refused: false, compacted: None }
    }
    fn capture(&mut self, event: Event) {
        if self.refused { return; }
        let old = self.layout.clone();
        match self.layout.push(event) {
            Ok(()) => self.accepted += 1,
            Err("capacity") => { assert_eq!(self.layout, old); self.refused = true; },
            Err(reason) => panic!("unexpected capture refusal: {reason}"),
        }
    }
    pub(super) fn core(&mut self, v: u32) { self.capture(Event::Core(v)); }
    pub(super) fn arm(&mut self, u: u32, v: u32, x: u32) { self.capture(Event::Arm(u,v,x)); }
    pub(super) fn project(&mut self, v: u32) { self.capture(Event::Project(v)); }

    pub(super) fn boundary(&mut self, g: &Graph, reverse: &Reverse, s: &[u8],
        ids: &[usize], arms: &[u64], p: u64, q: usize, c: u64) {
        let n = s.len();
        let e = g.edge.len();
        assert!(n <= 128);
        let mut events = Vec::new();
        let mut prefix = Vec::new();
        let mut records = Vec::new();
        let bound = n.checked_add(e).unwrap();
        events.try_reserve_exact(bound).expect("oracle event allocation");
        prefix.try_reserve_exact(e).expect("oracle prefix allocation");
        records.try_reserve_exact(bound).expect("oracle record allocation");
        // Independent reference traversal at the original scan boundary; raw ids are intact.
        for v in 0..n {
            if s[v] == 0 { events.push(Event::Core(v as u32)); }
            for i in g.offset[v]..g.offset[v+1] {
                let w = g.edge[i] as usize;
                if ids[v] != ids[w] { continue; }
                let x = u32::from(g.coefficient[i]);
                let slack = x.trailing_zeros() as i32 + i32::from(s[w])
                    - i32::from(s[v]) - i32::from(s[w]>0);
                assert!(slack >= 0);
                match (s[v]==0,s[w]==0) {
                    (true,false) | (false,true) if slack<2 =>
                        events.push(Event::Arm(v as u32,w as u32,x)),
                    (false,false) if slack==0 => events.push(Event::Project(w as u32)),
                    _ => (),
                }
            }
        }
        assert_eq!(events.iter().filter(|x| matches!(x,Event::Core(..))).count() as u64,c);
        assert_eq!(events.iter().filter(|x| matches!(x,Event::Arm(..))).count() as u64,p);
        assert_eq!(events.iter().filter(|x| matches!(x,Event::Project(..))).count(),q);
        let mut used = 0usize;
        let mut accepted = 0usize;
        for &ev in &events {
            let width = if matches!(ev,Event::Arm(..)) {2} else {1};
            if used + width > e { break; }
            used += width; accepted += 1;
            if let Event::Project(w) = ev { prefix.push(w); } else { records.push(ev); }
        }
        let total = q as u64 + 2*p + c;
        assert_eq!(self.refused,total>e as u64);
        assert_eq!((self.accepted,self.layout.used),(accepted,used));
        assert_eq!(&self.layout.words[..self.layout.q],prefix.as_slice());
        assert_eq!(self.layout.replay().unwrap(),records);
        assert_eq!(self.layout.tail-self.layout.q,e-used);
        println!("tail_fixture n={n} e={e} q={q} p={p} c={c} required={total} accepted={accepted} refused={}",self.refused);
        if self.refused {
            REFUSED.fetch_add(1,Ordering::Relaxed);
            return;
        }
        FIT.fetch_add(1,Ordering::Relaxed);
        assert_eq!(&self.layout.words[..q],&reverse.edge[..q]);
        let tail = self.layout.words[self.layout.tail..].to_vec();
        let mut active = 0usize;
        for v in 0..n {
            for i in reverse.offset[v]..reverse.offset[v+1] {
                let w = self.layout.words[i];
                if lane(arms[v],0)>0 && lane(arms[w as usize],2)>0 {
                    assert!(active<=i && i<q);
                    self.layout.words[active]=w; active+=1;
                }
            }
        }
        assert_eq!(&self.layout.words[self.layout.tail..],tail.as_slice());
        assert_eq!(self.layout.replay().unwrap(),records);
        self.compacted=Some(active);
    }

    pub(super) fn after_compaction(&self, reverse: &Reverse, active: usize) {
        if let Some(expected) = self.compacted {
            assert_eq!(expected,active);
            assert_eq!(&self.layout.words[..active],&reverse.edge[..active]);
        } else { assert!(self.refused); }
    }
}

#[test]
fn actual_tail_matched() {
    FIT.store(0,Ordering::Relaxed); REFUSED.store(0,Ordering::Relaxed);
    let mut supports=Vec::new();
    for mask in 1u32..64 {
        supports.push((0u16..6).filter(|&i|mask&(1u32<<i)!=0)
            .map(|i|[i,0,0,0]).collect::<Vec<_>>());
    }
    supports.push(vec![[3,2,0,0],[4,3,0,0],[5,2,0,0]]);
    for support in supports {
        let p=power(poly(&support),3).unwrap();
        let b=Box4::new(&p).unwrap(); assert!(b.size()<=128);
        let r=Residues::new(&b,4); let mut build=Budget::new();
        let d=quotient_distances(&p,&b,&r,3,&mut build).unwrap();
        let cls=classes(&p,&b,&r,3,&d,&mut build).unwrap();
        let (g,reverse)=graph_from_classes(&b,&r,&cls,&mut build).unwrap();
        let mut meter=Budget::new();
        cyclic_project_mode(&g,reverse,&b,3,&mut meter,true).unwrap();
    }
    let fit=FIT.load(Ordering::Relaxed); let refused=REFUSED.load(Ordering::Relaxed);
    assert_eq!(fit+refused,64);
    assert!(fit>0,"no successful actual storage witness");
    println!("tail_panel fit={fit} refused={refused}");
}
