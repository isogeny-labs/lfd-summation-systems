// Setup-inclusive sparse versus dense controls on synthetic packed rows only.
// Common packing, incoming arm discovery/routing, allocation, output, and BNC
// are outside this subtotal; not a production cap certificate.
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
struct Word { lo: u64, hi: u64 }
#[derive(Clone, Copy, Debug, Default, PartialEq, Eq)]
struct Meter { setup: u64, consume: u64 }
impl Meter {
    fn charge(&mut self, setup: bool, units: u64, cap: u64) -> Option<()> {
        if self.setup.checked_add(self.consume)?.checked_add(units)? > cap {
            return None;
        }
        if setup { self.setup = self.setup.checked_add(units)?; }
        else { self.consume = self.consume.checked_add(units)?; }
        Some(())
    }
    fn total(self) -> u64 { self.setup.checked_add(self.consume).unwrap() }
}
fn dense(c: &[Word], b: &[u8], cap: u64) -> Option<(Vec<Vec<Word>>, Meter)> {
    let mut meter = Meter::default();
    let mut out = vec![vec![Word::default(); c.len()]; b.len()];
    for (row, &weight) in out.iter_mut().zip(b) {
        assert!(weight < 4);
        if weight == 0 { continue; }
        for (d, s) in row.iter_mut().zip(c) {
            match weight {
                0 => {}
                1 | 3 => {
                    meter.charge(false, if weight == 1 {5} else {6}, cap)?;
                    d.hi ^= d.lo & s.lo;
                    d.hi ^= s.hi;
                    if weight == 3 { d.hi ^= s.lo; }
                    d.lo ^= s.lo;
                }
                2 => { meter.charge(false, 2, cap)?; d.hi ^= s.lo; }
                _ => panic!("weight outside mod4"),
            }
        }
    }
    Some((out, meter))
}
// Apply a single source row to existing destination planes, preserving carries.
fn sparse_into(c: &[Word], b: &[u8], out: &mut [Vec<Word>],
               meter: &mut Meter, cap: u64) -> Option<()> {
    assert_eq!(b.len(), out.len());
    assert!(b.iter().all(|&v| v < 4));
    assert!(out.iter().all(|row| row.len() == c.len()));
    if b.iter().all(|&v| v == 0) { return Some(()); }
    let i1 = b.contains(&1);
    let i3 = b.contains(&3);
    let mut low = Vec::new();
    let mut high = Vec::new();
    let mut transformed = Vec::new();
    for (j, s) in c.iter().enumerate() {
        // one word visit and one predicate for L
        meter.charge(true, 2, cap)?;
        if s.lo != 0 { meter.charge(true, 1, cap)?; low.push((j,s.lo)); }
        if i1 {
            meter.charge(true, 1, cap)?;
            if s.hi != 0 { meter.charge(true, 1, cap)?; high.push((j,s.hi)); }
        }
        if i3 {
            meter.charge(true, 2, cap)?;
            let t = s.hi ^ s.lo;
            if t != 0 { meter.charge(true, 1, cap)?; transformed.push((j,t)); }
        }
    }
    for (row, &weight) in out.iter_mut().zip(b) {
        match weight {
            0 => {}
            1 | 3 => {
                for &(j,l) in &low {
                    meter.charge(false, 4, cap)?;
                    let carry = row[j].lo & l;
                    row[j].hi ^= carry;
                    row[j].lo ^= l;
                }
                let list = if weight == 1 { &high } else { &transformed };
                for &(j,h) in list {
                    meter.charge(false, 2, cap)?;
                    row[j].hi ^= h;
                }
            }
            2 => {
                for &(j,l) in &low {
                    meter.charge(false, 2, cap)?;
                    row[j].hi ^= l;
                }
            }
            _ => unreachable!(),
        }
    }
    Some(())
}
fn sparse(c: &[Word], b: &[u8], cap: u64) -> Option<(Vec<Vec<Word>>, Meter)> {
    let mut out = vec![vec![Word::default(); c.len()]; b.len()];
    let mut meter = Meter::default();
    sparse_into(c,b,&mut out,&mut meter,cap)?;
    Some((out,meter))
}
fn scalar(c: &[Word], b: &[u8]) -> Vec<Vec<Word>> {
    b.iter().map(|&v| c.iter().map(|s| {
        let mut w = Word::default();
        for bit in 0..64 {
            let x = ((s.lo >> bit)&1) + 2*((s.hi >> bit)&1);
            let z = (x*u64::from(v))&3;
            w.lo |= (z&1)<<bit;
            w.hi |= (z>>1)<<bit;
        }
        w
    }).collect()).collect()
}
fn expected(c: &[Word], b: &[u8]) -> (Meter,Meter) {
    let n = |v| b.iter().filter(|&&x| x==v).count() as u64;
    let (b1,b2,b3) = (n(1),n(2),n(3));
    let w = c.len() as u64;
    let l = c.iter().filter(|x| x.lo!=0).count() as u64;
    let h = c.iter().filter(|x| x.hi!=0).count() as u64;
    let t = c.iter().filter(|x| x.lo!=x.hi).count() as u64;
    let i1 = u64::from(b1>0);
    let i3 = u64::from(b3>0);
    let setup = if b1+b2+b3==0 {0} else {w*(2+i1+2*i3)+l+i1*h+i3*t};
    (Meter{setup:0,consume:w*(5*b1+2*b2+6*b3)},
     Meter{setup,consume:(4*(b1+b3)+2*b2)*l+2*b1*h+2*b3*t})
}
fn check(c: &[Word], b: &[u8]) {
    let (d,dm)=dense(c,b,u64::MAX).unwrap();
    let (s,sm)=sparse(c,b,u64::MAX).unwrap();
    assert_eq!(d,scalar(c,b));
    assert_eq!(s,d);
    assert_eq!((dm,sm),expected(c,b));
    assert_eq!(dense(c,b,dm.total()),Some((d,dm)));
    assert_eq!(sparse(c,b,sm.total()),Some((s,sm)));
    if dm.total()>0 { assert!(dense(c,b,dm.total()-1).is_none()); }
    if sm.total()>0 { assert!(sparse(c,b,sm.total()-1).is_none()); }
}
#[test]
fn exhaustive_two_words_four_arms() {
    // 16 choices for each word (two bits per plane), 256 arm assignments.
    for v in 0..65536u32 {
        let c = [Word{lo:u64::from(v&3),hi:u64::from((v>>2)&3)},
                 Word{lo:u64::from((v>>4)&3),hi:u64::from((v>>6)&3)}];
        let b: Vec<u8>=(0..4).map(|i| ((v>>(8+2*i))&3) as u8).collect();
        check(&c,&b);
    }
}
#[test]
fn boundaries_and_setup_reversal() {
    for width in [0usize,1,2,3,65] {
        let c:Vec<_>=(0..width).map(|i| match i%4 {
            0=>Word{lo:0,hi:1<<63}, 1=>Word{lo:u64::MAX,hi:u64::MAX},
            2=>Word{lo:1,hi:0}, _=>Word::default(),
        }).collect();
        for b in [&[][..], &[0,0][..], &[1,2,3,1][..], &[3,3][..]] {
            check(&c,b);
        }
    }
    let c=[Word{lo:1,hi:0},Word::default()];
    let (d,s)=expected(&c,&[1]); assert_eq!((d.total(),s.total()),(10,11));
    let (d,s)=expected(&c,&[1,1]); assert_eq!((d.total(),s.total()),(20,15));
}
#[test]
fn accumulation_carries_and_checked_refusal() {
    for x in 0..4u64 { for y in 0..4u64 { for b in 0..4u8 {
        let c=[Word{lo:y&1,hi:y>>1}];
        let mut out=vec![vec![Word{lo:x&1,hi:x>>1}]];
        let mut meter=Meter::default();
        sparse_into(&c,&[b],&mut out,&mut meter,u64::MAX).unwrap();
        let z=(x+y*u64::from(b))&3;
        assert_eq!(out[0][0],Word{lo:z&1,hi:z>>1});
        assert_eq!(meter,expected(&c,&[b]).1);
    }}}
    let mut meter=Meter{setup:u64::MAX,consume:0};
    assert!(meter.charge(false,1,u64::MAX).is_none());
    assert_eq!(meter.setup,u64::MAX);
}
