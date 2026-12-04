// Deterministic test-only controls; not production or frozen census.
const MASK: u32 = (1 << 18) - 1;
const CORE: u32 = 1 << 31;
const ARM_END: u32 = 1 << 30;

#[derive(Clone, Copy, Debug, PartialEq, Eq)]
enum Event { Project(u32), Core(u32), Arm(u32,u32,u32) }

#[derive(Clone, Debug, PartialEq, Eq)]
struct Layout { words: Vec<u32>, q: usize, tail: usize, used: usize, limit: usize }
impl Layout {
    fn new(e: usize, limit: usize) -> Self {
        Self { words: vec![0xdeadbeef; e], q: 0, tail: e, used: 0, limit }
    }
    fn push(&mut self, event: Event) -> Result<(), &'static str> {
        let width = match event {
            Event::Project(v) | Event::Core(v) if v <= MASK => 1,
            Event::Arm(u,v,x) if u <= MASK && v <= MASK && (1..=7).contains(&x) => 2,
            _ => return Err("label"),
        };
        if self.tail.checked_sub(self.q).ok_or("layout")? < width { return Err("capacity"); }
        let cost = self.used.checked_add(width).ok_or("meter")?;
        if cost > self.limit { return Err("meter"); }
        match event {
            Event::Project(v) => { self.words[self.q] = v; self.q += 1; }
            Event::Core(v) => { self.tail -= 1; self.words[self.tail] = CORE | v; }
            Event::Arm(u,v,x) => {
                self.tail -= 2;
                self.words[self.tail] = u;
                self.words[self.tail+1] = ARM_END | (x << 18) | v;
            }
        }
        self.used = cost;
        Ok(())
    }
    // Read from the high end in chronological append order.
    fn replay(&self) -> Result<Vec<Event>, &'static str> {
        let mut out = Vec::new();
        let mut i = self.words.len();
        while i > self.tail {
            let last = self.words[i-1];
            if last & !MASK == CORE {
                out.push(Event::Core(last & MASK)); i -= 1;
            } else if last & !(MASK | (7 << 18)) == ARM_END && i-self.tail >= 2 {
                let u = self.words[i-2]; let x = (last >> 18) & 7;
                if u > MASK || x == 0 { return Err("arm"); }
                out.push(Event::Arm(u,last & MASK,x)); i -= 2;
            } else { return Err("tag"); }
        }
        Ok(out)
    }
}

#[test]
fn interleavings_and_compaction() {
    // Exhaustive 3^6 event patterns, deterministic labels; all capacities
    // from zero through one above required width. Test-only oracle allocations.
    for pattern in 0..729usize {
        let mut z = pattern;
        let mut events = Vec::new();
        for i in 0..6u32 {
            events.push(match z%3 {
                0 => Event::Project(i),
                1 => Event::Core(i),
                _ => Event::Arm(i,MASK-i,1+i),
            });
            z /= 3;
        }
        let width = |e: &Event| if matches!(e,Event::Arm(..)) {2} else {1};
        let need: usize = events.iter().map(width).sum();
        for cap in 0..=need+1 {
            let mut l = Layout::new(cap,usize::MAX);
            let mut projected = Vec::new();
            let mut records = Vec::new();
            let mut used = 0;
            for &e in &events {
                let old = l.clone();
                if used + width(&e) > cap {
                    assert_eq!(l.push(e),Err("capacity"));
                    assert_eq!(l,old);
                    break;
                }
                l.push(e).unwrap();
                used += width(&e);
                if let Event::Project(v) = e { projected.push(v); }
                else { records.push(e); }
                assert_eq!(l.used,used);
                assert_eq!(&l.words[..l.q],projected.as_slice());
                assert_eq!(l.replay().unwrap(),records);
            }
            let tail = l.words[l.tail..].to_vec();
            let mut dst = 0;
            for i in 0..l.q {
                if l.words[i] % 2 == 0 { l.words[dst] = l.words[i]; dst += 1; }
            }
            assert_eq!(&l.words[l.tail..],tail.as_slice());
            assert_eq!(l.replay().unwrap(),records);
        }
    }
}

#[test]
fn exact_meter_and_bad_tags() {
    let mut l = Layout::new(4,3);
    l.push(Event::Core(MASK)).unwrap();
    l.push(Event::Arm(0,MASK,7)).unwrap();
    assert_eq!(l.replay().unwrap(),vec![Event::Core(MASK),Event::Arm(0,MASK,7)]);
    let old = l.clone();
    assert_eq!(l.push(Event::Project(0)),Err("meter"));
    assert_eq!(l,old);
    assert_eq!(l.push(Event::Core(MASK+1)),Err("label"));
    assert_eq!(l,old);
    l.words[2] = ARM_END; // invalid coefficient in trailer
    assert!(l.replay().is_err());
    let mut empty = Layout::new(0,1);
    assert_eq!(empty.push(Event::Core(0)),Err("capacity"));
}
