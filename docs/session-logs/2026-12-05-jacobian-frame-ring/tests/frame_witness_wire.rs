//! Candidate wire layer only; not the frozen producer/receipt protocol.
//! Independent wire DTOs; arithmetic replay integration is a separate gate.
//! The already-qualified checker and its exact source pin remain unchanged.
use num_bigint::{BigInt, Sign};
use num_traits::{One, Zero};
const LIMIT: u64 = 131_072;
const DIM: usize = 130;
#[derive(Clone, Debug, PartialEq, Eq)]
struct R(BigInt, BigInt);
#[derive(Clone, Debug, PartialEq, Eq)]
struct Witness {
    delta: BigInt, v: Vec<R>, g: R, w: Vec<R>, u: Vec<R>,
    h: R, x: Vec<R>, t: Vec<R>, degree: BigInt,
}
fn r(a:i64,b:i64)->R { R(a.into(),b.into()) }
fn z(a:i64)->R { r(a,0) }
fn first(delta:i64,h:i64,degree:i64)->Witness {
    Witness { delta:delta.into(), v:vec![z(1)], g:z(1), w:vec![z(1)], u:vec![z(1)],
        h:z(h), x:vec![z(1),z(0)], t:vec![z(1),z(0)], degree:degree.into() }
}
fn second(delta:i64,prev:i64,degree:i64)->Witness {
    Witness { delta:delta.into(), v:vec![z(0),z(prev)], g:z(prev), w:vec![z(0),z(1)],
        u:vec![z(0),z(1)], h:z(1), x:vec![z(0),z(1)], t:vec![z(0),z(1)], degree:degree.into() }
}
use std::io::{self, Read};

const MAGIC: &[u8; 8] = b"JFWIRE01";
const HEADER: usize = 8 + 2 + 4 * 32;
const INT_BYTES: usize = (LIMIT / 8) as usize;
const MAX_ROW: usize = 24 * 1024 * 1024;
const MAX_STREAM: usize = 128 * 1024 * 1024;
type Binding = [[u8; 32]; 4]; // H, B, determinant receipt, treatment/contract bytes
#[derive(Debug, PartialEq, Eq)]
enum WireError { Shape, Binding, Encoding, Cap, Io, Truncated, State }
type WRes<T> = Result<T, WireError>;

fn header(n: usize, binding: &Binding) -> WRes<Vec<u8>> {
    if n == 0 || n > DIM { return Err(WireError::Shape); }
    let mut out = Vec::with_capacity(HEADER);
    out.extend_from_slice(MAGIC);
    out.extend_from_slice(&(n as u16).to_be_bytes());
    for h in binding { out.extend_from_slice(h); }
    Ok(out)
}
fn put_int(out: &mut Vec<u8>, a: &BigInt) -> WRes<()> {
    if a.bits() > LIMIT { return Err(WireError::Cap); }
    let (sign, mut bytes) = a.to_bytes_be();
    // BigInt's representation of zero is not the wire representation.
    let tag = match sign { Sign::NoSign => { bytes.clear(); 0 }, Sign::Plus => 1, Sign::Minus => 2 };
    if out.len().checked_add(5 + bytes.len()).ok_or(WireError::Cap)? > MAX_ROW + 5 {
        return Err(WireError::Cap);
    }
    out.push(tag);
    out.extend_from_slice(&(bytes.len() as u32).to_be_bytes());
    out.extend_from_slice(&bytes);
    Ok(())
}
fn put_ring(out: &mut Vec<u8>, a: &R) -> WRes<()> {
    put_int(out, &a.0)?;
    put_int(out, &a.1)
}
// j is one-based. This prepares exactly one row, not a complete target frame.
fn encode_row(n: usize, j: usize, w: &Witness) -> WRes<Vec<u8>> {
    if n == 0 || n > DIM || j == 0 || j > n ||
        w.v.len() != j || w.w.len() != j || w.u.len() != j ||
        w.x.len() != n || w.t.len() != n { return Err(WireError::Shape); }
    let mut len = 2usize;
    let mut add = |a: &BigInt| -> WRes<()> {
        if a.bits() > LIMIT { return Err(WireError::Cap); }
        len = len.checked_add(5 + ((a.bits() + 7) / 8) as usize).ok_or(WireError::Cap)?;
        if len > MAX_ROW { return Err(WireError::Cap); }
        Ok(())
    };
    add(&w.delta)?; add(&w.degree)?;
    for a in [&w.g, &w.h].into_iter().chain(
        [&w.v, &w.w, &w.u, &w.x, &w.t].into_iter().flat_map(|v|v.iter())) {
        add(&a.0)?; add(&a.1)?;
    }
    // One pre-sized record allocation, not a payload plus its copy.
    let mut record = Vec::with_capacity(5 + len);
    record.push(1);
    record.extend_from_slice(&(len as u32).to_be_bytes());
    record.extend_from_slice(&(j as u16).to_be_bytes());
    put_int(&mut record, &w.delta)?;
    put_int(&mut record, &w.degree)?;
    for a in [&w.g, &w.h] { put_ring(&mut record, a)?; }
    for v in [&w.v, &w.w, &w.u, &w.x, &w.t] {
        for a in v { put_ring(&mut record, a)?; }
    }
    if record.len() != 5 + len { return Err(WireError::Encoding); }
    Ok(record)
}
fn take<'a>(data: &mut &'a [u8], n: usize) -> WRes<&'a [u8]> {
    if n > data.len() { return Err(WireError::Encoding); }
    let (a, b) = data.split_at(n);
    *data = b;
    Ok(a)
}
fn get_int(data: &mut &[u8]) -> WRes<BigInt> {
    let sign = take(data, 1)?[0];
    let n = u32::from_be_bytes(take(data, 4)?.try_into().unwrap()) as usize;
    if n > INT_BYTES { return Err(WireError::Cap); }
    let bytes = take(data, n)?;
    match sign {
        0 if n == 0 => Ok(BigInt::zero()),
        1 | 2 if n > 0 && bytes[0] != 0 => Ok(BigInt::from_bytes_be(
            if sign == 1 { Sign::Plus } else { Sign::Minus }, bytes)),
        _ => Err(WireError::Encoding),
    }
}
fn get_ring(data: &mut &[u8]) -> WRes<R> { Ok(R(get_int(data)?, get_int(data)?)) }
fn get_vec(data: &mut &[u8], n: usize) -> WRes<Vec<R>> {
    (0..n).map(|_| get_ring(data)).collect()
}
fn decode_row(n: usize, j: usize, mut data: &[u8]) -> WRes<Witness> {
    if n == 0 || n > DIM || j == 0 || j > n { return Err(WireError::Shape); }
    if u16::from_be_bytes(take(&mut data, 2)?.try_into().unwrap()) as usize != j {
        return Err(WireError::Shape);
    }
    let delta = get_int(&mut data)?;
    let degree = get_int(&mut data)?;
    let g = get_ring(&mut data)?;
    let h = get_ring(&mut data)?;
    let v = get_vec(&mut data, j)?;
    let w = get_vec(&mut data, j)?;
    let u = get_vec(&mut data, j)?;
    let x = get_vec(&mut data, n)?;
    let t = get_vec(&mut data, n)?;
    if !data.is_empty() { return Err(WireError::Encoding); }
    Ok(Witness { delta, degree, g, h, v, w, u, x, t })
}
fn exact<Rd: Read>(reader: &mut Rd, bytes: &mut [u8]) -> WRes<()> {
    reader.read_exact(bytes).map_err(|e| if e.kind() == io::ErrorKind::UnexpectedEof {
        WireError::Truncated
    } else { WireError::Io })
}
#[derive(Debug, PartialEq, Eq)]
enum Stop { Complete, Censored(u8), Interrupted }
// A decoded row is NOT an algebraically verified row. A terminal Complete
// certifies syntax/count only. Caller must replay each row and bind actual bytes.
enum Event { Row(Witness), End(Stop) }
struct WireReader<Rd> { reader: Rd, n: usize, next: usize, used: usize, cap: usize, done: bool }
impl<Rd: Read> WireReader<Rd> {
    fn new(mut reader: Rd, n: usize, binding: &Binding, cap: usize) -> WRes<Self> {
        let expected = header(n, binding)?;
        if cap < HEADER || cap > MAX_STREAM { return Err(WireError::Cap); }
        let mut actual = [0u8; HEADER];
        exact(&mut reader, &mut actual)?;
        if actual[..] != expected[..] { return Err(WireError::Binding); }
        Ok(Self { reader, n, next: 1, used: HEADER, cap, done: false })
    }
    fn reserve(&mut self, bytes: usize) -> WRes<()> {
        let next = self.used.checked_add(bytes).ok_or(WireError::Cap)?;
        if next > self.cap { return Err(WireError::Cap); }
        self.used = next;
        Ok(())
    }
    fn next(&mut self) -> WRes<Event> {
        if self.done { return Err(WireError::State); }
        let result = self.read_event();
        // An interrupted row is never delivered. All errors poison the stream.
        match result {
            Err(WireError::Truncated) => { self.done = true; Ok(Event::End(Stop::Interrupted)) }
            Err(e) => { self.done = true; Err(e) }
            Ok(Event::End(s)) => { self.done = true; Ok(Event::End(s)) }
            Ok(Event::Row(w)) => Ok(Event::Row(w)),
        }
    }
    fn read_event(&mut self) -> WRes<Event> {
        self.reserve(1)?;
        let mut tag = [0u8; 1];
        exact(&mut self.reader, &mut tag)?;
        match tag[0] {
            1 => {
                if self.next > self.n { return Err(WireError::Shape); }
                self.reserve(4)?;
                let mut len = [0; 4];
                exact(&mut self.reader, &mut len)?;
                let len = u32::from_be_bytes(len) as usize;
                // Check both declared bounds BEFORE allocating the row buffer.
                if len > MAX_ROW { return Err(WireError::Cap); }
                let fields = 6 * self.next + 4 * self.n + 6;
                if len < 2 + 5 * fields { return Err(WireError::Encoding); }
                if len > 2 + (5 + INT_BYTES) * fields { return Err(WireError::Cap); }
                self.reserve(len)?;
                let mut bytes = vec![0; len];
                exact(&mut self.reader, &mut bytes)?;
                let w = decode_row(self.n, self.next, &bytes)?;
                self.next += 1;
                Ok(Event::Row(w))
            }
            2 | 3 => {
                let stop = if tag[0] == 2 {
                    if self.next != self.n + 1 { return Err(WireError::Shape); }
                    Stop::Complete
                } else {
                    self.reserve(1)?;
                    let mut reason = [0u8; 1];
                    exact(&mut self.reader, &mut reason)?;
                    // 1 coefficient cap; 2 byte cap; 3 time; 4 memory.
                    if !(1..=4).contains(&reason[0]) { return Err(WireError::Encoding); }
                    Stop::Censored(reason[0])
                };
                // Constant-size EOF probe; never interpret a terminal prefix
                // as completion when additional bytes exist.
                let mut extra = [0u8; 1];
                loop {
                    match self.reader.read(&mut extra) {
                        Ok(0) => break,
                        Ok(_) => return Err(WireError::Encoding),
                        Err(e) if e.kind() == io::ErrorKind::Interrupted => continue,
                        Err(_) => return Err(WireError::Io),
                    }
                }
                Ok(Event::End(stop))
            }
            _ => Err(WireError::Encoding),
        }
    }
}
fn fixture_stream(binding: &Binding) -> Vec<u8> {
    let mut s = header(2, binding).unwrap();
    s.extend(encode_row(2, 1, &first(3, 1, 3)).unwrap());
    s.extend(encode_row(2, 2, &second(15, 3, 5)).unwrap());
    s.push(2);
    s
}
#[test]
fn wire_roundtrip_and_binding() {
    let binding = [[11; 32], [22; 32], [33; 32], [44; 32]];
    let s = fixture_stream(&binding);
    let mut reader = WireReader::new(s.as_slice(), 2, &binding, MAX_STREAM).unwrap();
    let mut rows = Vec::new(); // tiny matched control only, not target streaming replay
    loop {
        match reader.next().unwrap() {
            Event::Row(w) => rows.push(w),
            Event::End(stop) => { assert_eq!(stop, Stop::Complete); break; }
        }
    }
    assert_eq!(rows, vec![first(3,1,3),second(15,3,5)]);
    assert!(matches!(reader.next(), Err(WireError::State)));
    for i in 0..4 {
        let mut wrong = binding; wrong[i][0] ^= 1;
        assert!(matches!(WireReader::new(s.as_slice(), 2, &wrong, MAX_STREAM), Err(WireError::Binding)));
    }
    // Syntax success must not stand in for arithmetic verification.
    let bad = encode_row(2, 1, &first(5,1,5)).unwrap();
    let decoded = decode_row(2,1,&bad[5..]).unwrap();
    assert_eq!(decoded,first(5,1,5)); // rejected by the earlier algebraic checker, not this codec
}
#[test]
fn wire_every_truncation_and_censor() {
    let binding = [[0;32];4];
    let s = fixture_stream(&binding);
    let row1_end = HEADER + encode_row(2,1,&first(3,1,3)).unwrap().len();
    for cut in 0..s.len() {
        if cut < HEADER {
            assert!(matches!(WireReader::new(&s[..cut],2,&binding,MAX_STREAM),Err(WireError::Truncated)));
            continue;
        }
        let mut reader = WireReader::new(&s[..cut],2,&binding,MAX_STREAM).unwrap();
        let mut count = 0;
        loop { match reader.next().unwrap() {
            Event::Row(_) => count += 1,
            Event::End(stop) => { assert_eq!(stop,Stop::Interrupted); break; }
        }}
        assert_eq!(count, if cut < row1_end { 0 } else if cut < s.len()-1 { 1 } else { 2 });
    }
    for reason in 1..=4 {
        let mut censored = s[..row1_end].to_vec(); censored.extend([3,reason]);
        let mut reader = WireReader::new(censored.as_slice(),2,&binding,MAX_STREAM).unwrap();
        assert!(matches!(reader.next(),Ok(Event::Row(_))));
        assert!(matches!(reader.next(),Ok(Event::End(Stop::Censored(r))) if r==reason));
    }
}
#[test]
fn wire_rejects_lengths_canonicality_order_and_trailing() {
    let binding = [[0;32];4];
    let s = fixture_stream(&binding);
    let mut oversized = header(2,&binding).unwrap();
    oversized.push(1); oversized.extend_from_slice(&u32::MAX.to_be_bytes());
    let mut r = WireReader::new(oversized.as_slice(),2,&binding,MAX_STREAM).unwrap();
    assert!(matches!(r.next(),Err(WireError::Cap)));
    let mut r = WireReader::new(s.as_slice(),2,&binding,HEADER+5).unwrap();
    assert!(matches!(r.next(),Err(WireError::Cap)));
    for bytes in [vec![0,0,0,0,1,0],vec![1,0,0,0,0],vec![2,0,0,0,1,0],vec![9,0,0,0,0]] {
        assert_eq!(get_int(&mut bytes.as_slice()),Err(WireError::Encoding));
    }
    let mut too_long = vec![1]; too_long.extend_from_slice(&((INT_BYTES+1) as u32).to_be_bytes());
    assert_eq!(get_int(&mut too_long.as_slice()),Err(WireError::Cap));
    let mut wrong_order = s.clone(); wrong_order[HEADER+5+1] = 2;
    let mut r = WireReader::new(wrong_order.as_slice(),2,&binding,MAX_STREAM).unwrap();
    assert!(matches!(r.next(),Err(WireError::Shape)));
    let mut premature = header(2,&binding).unwrap(); premature.push(2);
    let mut r = WireReader::new(premature.as_slice(),2,&binding,MAX_STREAM).unwrap();
    assert!(matches!(r.next(),Err(WireError::Shape)));
    let mut trailing = s.clone(); trailing.push(0);
    let mut r = WireReader::new(trailing.as_slice(),2,&binding,MAX_STREAM).unwrap();
    assert!(matches!(r.next(),Ok(Event::Row(_))));
    assert!(matches!(r.next(),Ok(Event::Row(_))));
    assert!(matches!(r.next(),Err(WireError::Encoding)));
}
#[test]
fn wire_signed_nonrational_and_bit_limit() {
    let a = r(-2,-4);
    let mut b = Vec::new(); put_ring(&mut b,&a).unwrap();
    assert_eq!(get_ring(&mut b.as_slice()),Ok(a));
    let at_limit = BigInt::one() << (LIMIT as usize-1);
    let mut b = Vec::new(); put_int(&mut b,&at_limit).unwrap();
    assert_eq!(get_int(&mut b.as_slice()),Ok(at_limit));
    assert_eq!(put_int(&mut b,&(BigInt::one()<<LIMIT as usize)),Err(WireError::Cap));
    // Exact analytic worst-case row length fits the candidate cap.
    assert!(2+(6*DIM+4*DIM+6)*(INT_BYTES+5) <= MAX_ROW);
}
