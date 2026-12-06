// Fixed two-coordinate scratch certificate, not a production or frozen-row meter.
// PR462 theorem; Rust 1.90.0, no dependencies, deterministic tests.
// Execute only after separate scratch review/admission.
#[derive(Debug, PartialEq, Eq)]
enum Stop { SupportCap, Noncanonical, Modulus, Period, Residue, Budget(usize) }
#[derive(Debug, PartialEq, Eq)]
enum Outcome { Excluded(u8), InconclusiveWidth }

const ROW: usize = 0;
const DOT: usize = 1;
const GCD: usize = 2;
const WIDTH: usize = 3;
const POWER: usize = 4;
const MAX_SUPPORT: usize = 8;
// Scratch logical event envelope only; not time, bytes, or weighted operation units.
const ENVELOPE: [u32; 5] = [8, 16, 256, 2, 127];
struct Meter { used: [u32; 5], cap: [u32; 5] }
impl Meter {
    fn new(cap: [u32; 5]) -> Self { Self { used: [0; 5], cap } }
    fn tick(&mut self, i: usize) -> Result<(), Stop> {
        if self.used[i] >= self.cap[i] { return Err(Stop::Budget(i)); }
        self.used[i] += 1;
        Ok(())
    }
}

fn mul_mod(a: u64, b: u64, q: u64) -> u64 {
    ((u128::from(a) * u128::from(b)) % u128::from(q)) as u64
}
fn reduced(x: i128, q: u64) -> u64 {
    x.rem_euclid(i128::from(q)) as u64
}
fn period(mut k: u64, q: u64, meter: &mut Meter) -> Result<u64, Stop> {
    let mut acc = 1;
    let mut base = 2;
    while k != 0 {
        if k & 1 != 0 {
            meter.tick(POWER)?;
            acc = mul_mod(acc, base, q);
        }
        k >>= 1;
        if k != 0 {
            meter.tick(POWER)?;
            base = mul_mod(base, base, q);
        }
    }
    Ok(acc)
}
fn gcd(mut a: u64, mut b: u64, meter: &mut Meter) -> Result<u64, Stop> {
    while b != 0 {
        meter.tick(GCD)?;
        let next = a % b;
        a = b;
        b = next;
    }
    Ok(a)
}
fn certificate(
    support: &[[i64; 2]], h: [i64; 2], q: u64, k: u64, meter: &mut Meter,
) -> Result<Outcome, Stop> {
    if support.len() > MAX_SUPPORT { return Err(Stop::SupportCap); }
    if support.is_empty() { return Ok(Outcome::Excluded(0)); }
    if q <= 1 || q % 2 == 0 { return Err(Stop::Modulus); }
    if k == 0 || k % 31 == 0 { return Err(Stop::Period); }
    if period(k, q, meter)? != 1 { return Err(Stop::Period); }
    let a0 = support[0];
    let mut lo = a0;
    let mut hi = a0;
    for (i, a) in support.iter().enumerate() {
        meter.tick(ROW)?;
        if i != 0 && support[i - 1] >= *a { return Err(Stop::Noncanonical); }
        let mut residue = 0u64;
        for j in 0..2 {
            meter.tick(DOT)?;
            let delta = i128::from(a[j]) - i128::from(a0[j]);
            let term = mul_mod(reduced(delta, q), reduced(i128::from(h[j]), q), q);
            residue = ((u128::from(residue) + u128::from(term)) % u128::from(q)) as u64;
            lo[j] = lo[j].min(a[j]);
            hi[j] = hi[j].max(a[j]);
        }
        if residue != 0 { return Err(Stop::Residue); }
    }
    let w = [
        (i128::from(hi[0]) - i128::from(lo[0]) + 1) as u128,
        (i128::from(hi[1]) - i128::from(lo[1]) + 1) as u128,
    ];
    let mut bound = 5u128;
    for j in 0..2 {
        let g = gcd(q, reduced(i128::from(h[j]), q), meter)?;
        meter.tick(WIDTH)?;
        let step = u128::from(q / g);
        let layer = w[j] / step + u128::from(w[j] % step != 0);
        // Saturate each positive factor before multiplying; the exact decision
        // U<=4 is preserved even when the raw box product is 2^128.
        bound = bound.min(layer.min(5) * w[1 - j].min(5));
    }
    if bound <= 4 { Ok(Outcome::Excluded(bound as u8)) } else { Ok(Outcome::InconclusiveWidth) }
}

fn run(s: &[[i64; 2]], h: [i64; 2], q: u64, k: u64) -> Result<Outcome, Stop> {
    certificate(s, h, q, k, &mut Meter::new(ENVELOPE))
}

// Independent small literal-box residue count: no certificate arithmetic,
// no hull inference, and no graph construction. Only called on tiny controls.
fn literal_max(lo: [i64; 2], hi: [i64; 2], a0: [i64; 2], h: [i64; 2], q: i64) -> u32 {
    assert!((2..=31).contains(&q));
    assert!(hi[0] - lo[0] < 64 && hi[1] - lo[1] < 64);
    let mut counts = [0u32; 32];
    for x in lo[0]..=hi[0] {
        for y in lo[1]..=hi[1] {
            let r = ((x - a0[0]) * h[0] + (y - a0[1]) * h[1]).rem_euclid(q);
            counts[r as usize] += 1;
        }
    }
    *counts.iter().max().unwrap()
}

#[test]
fn literal_controls() {
    assert_eq!(run(&[[0,0],[31,0]], [1,0], 31, 5), Ok(Outcome::Excluded(2)));
    assert_eq!(literal_max([0,0],[31,0],[0,0],[1,0],31),2);
    let rect = [[0,0],[0,1],[7,0]];
    assert_eq!(run(&rect,[1,0],7,3), Ok(Outcome::Excluded(4)));
    assert_eq!(literal_max([0,0],[7,1],[0,0],[1,0],7),4);
    assert_eq!(run(&[[0,0],[1,0],[0,7]], [0,1],7,3), Err(Stop::Noncanonical));
    assert_eq!(run(&[[0,0],[0,7],[1,0]], [0,1],7,3), Ok(Outcome::Excluded(4)));
    assert_eq!(run(&[[-9,-3],[-9,-2],[-2,-3]], [1,0],7,3), Ok(Outcome::Excluded(4)));
    assert_eq!(run(&[[0,0],[1,1],[7,0]], [1,0],7,3), Err(Stop::Residue));
    assert_eq!(run(&[[0,0],[35,0]], [1,0],7,3), Ok(Outcome::InconclusiveWidth));
    assert_eq!(literal_max([0,0],[35,0],[0,0],[1,0],7),6);
    assert_eq!(run(&[[0,0],[2147483647,0]], [1,0],2147483647,31), Err(Stop::Period));
    assert_eq!(run(&[[0,0],[3,0]], [3,0],9,6), Ok(Outcome::Excluded(2)));
    assert_eq!(literal_max([0,0],[3,0],[0,0],[3,0],9),2);
    assert_eq!(run(&rect, [1,0],7,1), Err(Stop::Period));
    assert_eq!(run(&rect, [1,0],8,3), Err(Stop::Modulus));
    assert_eq!(run(&[[0,0],[0,0]], [1,0],7,3), Err(Stop::Noncanonical));
    assert_eq!(run(&[], [0,0],0,0), Ok(Outcome::Excluded(0)));
    assert_eq!(run(&[[0,0];9], [1,0],7,3), Err(Stop::SupportCap));
}

#[test]
fn integer_and_budget_boundaries() {
    let wide = [[i64::MIN,0],[i64::MAX,0]];
    assert_eq!(run(&wide,[i64::MIN,0],u64::MAX,64), Ok(Outcome::Excluded(2)));
    assert_eq!(run(&wide,[1,0],3,2), Ok(Outcome::InconclusiveWidth));
    // Both widths 2^64; the unsaturated rectangular product is 2^128.
    let square = [[i64::MIN,i64::MIN],[i64::MAX,i64::MAX]];
    assert_eq!(run(&square,[1,0],u64::MAX,64), Ok(Outcome::InconclusiveWidth));
    let s = [[0,0],[0,1],[7,0]];
    let mut full = Meter::new(ENVELOPE);
    assert_eq!(certificate(&s,[1,0],7,3,&mut full), Ok(Outcome::Excluded(4)));
    // k=3: two accumulator multiplies, one square. gcd(7,1)=1 step,
    // gcd(7,0)=0 steps. One event per coordinate width.
    assert_eq!(full.used, [3,6,1,2,3]);
    let mut exact = Meter::new(full.used);
    assert_eq!(certificate(&s,[1,0],7,3,&mut exact), Ok(Outcome::Excluded(4)));
    assert_eq!(exact.used, full.used);
    for i in 0..5 {
        let mut caps = full.used;
        caps[i] -= 1;
        let mut short = Meter::new(caps);
        assert_eq!(certificate(&s,[1,0],7,3,&mut short), Err(Stop::Budget(i)));
        assert_eq!(short.used[i], caps[i]);
        assert!(short.used.iter().zip(caps).all(|(a,b)| *a <= b));
    }
}
