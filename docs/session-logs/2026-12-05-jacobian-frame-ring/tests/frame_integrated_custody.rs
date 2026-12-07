//! Explicit replacement candidate derived from auth blob a3a3a2aa57e2863fa2d448912c82bc561db795ec; original unchanged.
//! Separate candidate integration harness, copied from incremental verifier blob 52e57bc09a6f93727263e846dcbb653448a989cc.
//! Candidate incremental replay, not the frozen producer or target acceptance.
//! Derived from independently qualified checker cb8950aa23c695e75da91802ad1bed3a9847e553
//! and codec ae3b0f0344ee13fce3c88b27a03cf900e0af153f; originals unchanged.
use num_bigint::{BigInt, Sign};
use num_traits::{One, Zero, Signed};

const LIMIT: u64 = 131_072;
const DIM: usize = 130;
#[derive(Debug, PartialEq, Eq)]
enum Error { Shape, Cap, Minor, Content, Degree }
type Res<T> = Result<T, Error>;
#[derive(Clone, Debug, PartialEq, Eq)]
struct R(BigInt, BigInt); // alpha^2 + alpha + 2 = 0
fn z(a: i64) -> R { r(a, 0) }
fn r(a: i64, b: i64) -> R { R(a.into(), b.into()) }
fn checked(x: BigInt) -> Res<BigInt> {
    if x.bits() > LIMIT { Err(Error::Cap) } else { Ok(x) }
}
fn mul_i(a: &BigInt, b: &BigInt) -> Res<BigInt> {
    if !a.is_zero() && !b.is_zero() &&
        a.bits().saturating_add(b.bits()).saturating_sub(1) > LIMIT {
        return Err(Error::Cap);
    }
    checked(a*b)
}
impl R {
    fn check(&self) -> Res<()> {
        if self.0.bits().max(self.1.bits()) > LIMIT { Err(Error::Cap) } else { Ok(()) }
    }
    fn add(&self, y: &R) -> Res<R> {
        Ok(R(checked(&self.0+&y.0)?, checked(&self.1+&y.1)?))
    }
    fn conj(&self) -> Res<R> {
        Ok(R(checked(&self.0-&self.1)?, checked(-&self.1)?))
    }
    fn mul(&self, y: &R) -> Res<R> {
        let ac=mul_i(&self.0,&y.0)?;
        let bd=mul_i(&self.1,&y.1)?;
        let ad=mul_i(&self.0,&y.1)?;
        let bc=mul_i(&self.1,&y.0)?;
        let two_bd=checked(&bd+&bd)?;
        Ok(R(checked(ac-two_bd)?, checked(checked(ad+bc)?-bd)?))
    }
    fn norm(&self) -> Res<BigInt> {
        let t=self.mul(&self.conj()?)?;
        if !t.1.is_zero() || !t.0.is_positive() { return Err(Error::Content); }
        Ok(t.0)
    }
}
fn dot(x: &[R], y: &[R], hermitian: bool) -> Res<R> {
    if x.len()!=y.len() { return Err(Error::Shape); }
    let mut s=z(0);
    for (a,b) in x.iter().zip(y) {
        let a=if hermitian { a.conj()? } else { a.clone() };
        s=s.add(&a.mul(b)?)?;
    }
    Ok(s)
}
fn mv(m: &[Vec<R>], x: &[R]) -> Res<Vec<R>> {
    m.iter().map(|row|dot(row,x,false)).collect()
}
#[derive(Clone, Debug, PartialEq, Eq)]
struct Witness {
    delta: BigInt,
    v: Vec<R>, // supported prefix only
    g: R,
    w: Vec<R>, // v/g
    u: Vec<R>, // non-Hermitian Bezout row
    h: R,
    x: Vec<R>, // B*w/h, full original lattice
    t: Vec<R>, // non-Hermitian Bezout row
    degree: BigInt,
}

struct Replay<'a> {
    h: &'a [Vec<R>], b: &'a [Vec<R>], prev: BigInt, count: usize,
}
impl<'a> Replay<'a> {
    fn new(h: &'a [Vec<R>], b: &'a [Vec<R>]) -> Res<Self> {
    let n=h.len();
    if n==0 || n>DIM || b.len()!=n ||
        h.iter().chain(b).any(|row|row.len()!=n) { return Err(Error::Shape); }
    for a in h.iter().chain(b).flatten() { a.check()?; }
    for i in 0..n { for j in 0..n {
        if h[i][j].conj()?!=h[j][i] { return Err(Error::Shape); }
    }}

        Ok(Self { h, b, prev: BigInt::one(), count: 0 })
    }
    fn accept(&mut self, c: &Witness) -> Res<()> {
        let h=self.h; let b=self.b; let n=h.len(); let j=self.count;
        if j>=n { return Err(Error::Shape); }
        let prev=&self.prev;
        let p=j+1;
        if c.v.len()!=p || c.w.len()!=p || c.u.len()!=p ||
            c.x.len()!=n || c.t.len()!=n { return Err(Error::Shape); }
        for a in c.v.iter().chain(&c.w).chain(&c.u).chain(&c.x).chain(&c.t)
            .chain([&c.g,&c.h]) { a.check()?; }
        if c.delta.bits().max(c.degree.bits())>LIMIT { return Err(Error::Cap); }
        if !c.delta.is_positive() || !c.degree.is_positive() ||
            c.v[j]!=R((*prev).clone(),BigInt::zero()) { return Err(Error::Minor); }
        // Compute B*v and H*B*v; then each row of B^* gives the exact prefix
        // equation. No Bareiss or trusted precomputed K.
        let bv: Vec<R>=b.iter().map(|row|dot(&row[..p],&c.v,false)).collect::<Res<_>>()?;
        let hbv=mv(h,&bv)?;
        for i in 0..p {
            let bi: Vec<R>=b.iter().map(|row|row[i].clone()).collect();
            let expected=if i==j { R(c.delta.clone(),BigInt::zero()) } else { z(0) };
            if dot(&bi,&hbv,true)?!=expected { return Err(Error::Minor); }
        }
        for i in 0..p {
            if c.g.mul(&c.w[i])?!=c.v[i] { return Err(Error::Content); }
        }
        if dot(&c.u,&c.w,false)?!=z(1) { return Err(Error::Content); }
        let bw: Vec<R>=b.iter().map(|row|dot(&row[..p],&c.w,false)).collect::<Res<_>>()?;
        for i in 0..n {
            if c.h.mul(&c.x[i])?!=bw[i] { return Err(Error::Content); }
        }
        if dot(&c.t,&c.x,false)?!=z(1) { return Err(Error::Content); }
        let ng=c.g.norm()?;
        let nh=c.h.norm()?;
        if mul_i(&mul_i(&c.degree,&ng)?,&nh)?!=mul_i(prev,&c.delta)? ||
            dot(&c.x,&mv(h,&c.x)?,true)?!=R(c.degree.clone(),BigInt::zero()) {
            return Err(Error::Degree);
        }

        self.prev=c.delta.clone();
        self.count+=1;
        Ok(())
    }
}
fn diag(a:i64,b:i64)->Vec<Vec<R>> { vec![vec![z(a),z(0)],vec![z(0),z(b)]] }
fn first(delta:i64,h:i64,degree:i64)->Witness {
    Witness{delta:delta.into(),v:vec![z(1)],g:z(1),w:vec![z(1)],u:vec![z(1)],
        h:z(h),x:vec![z(1),z(0)],t:vec![z(1),z(0)],degree:degree.into()}
}
fn second(delta:i64,prev:i64,degree:i64)->Witness {
    Witness{delta:delta.into(),v:vec![z(0),z(prev)],g:z(prev),w:vec![z(0),z(1)],
        u:vec![z(0),z(1)],h:z(1),x:vec![z(0),z(1)],t:vec![z(0),z(1)],
        degree:degree.into()}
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

#[derive(Debug, PartialEq, Eq)]
enum ReplayError { Wire(WireError), Arithmetic(Error) }
#[derive(Debug, PartialEq, Eq)]
struct Report { verified: usize, outcome: Result<Stop, ReplayError> }
// Only successfully checked rows are counted. A syntactic terminal is not
// sufficient: no complete status is returned after any arithmetic error.
// Prefix evidence is diagnostic; input authentication, determinant binding,
// full frame acceptance and external process durability are separate gates.
fn replay<Rd: Read>(reader: Rd, h: &[Vec<R>], b: &[Vec<R>],
                    binding: &Binding, cap: usize) -> Report {
    let mut state=match Replay::new(h,b) {
        Ok(s)=>s, Err(e)=>return Report{verified:0,outcome:Err(ReplayError::Arithmetic(e))}
    };
    let mut wire=match WireReader::new(reader,h.len(),binding,cap) {
        Ok(w)=>w, Err(e)=>return Report{verified:0,outcome:Err(ReplayError::Wire(e))}
    };
    let outcome=loop {
        match wire.next() {
            Ok(Event::Row(w)) => {
                if let Err(e)=state.accept(&w) { break Err(ReplayError::Arithmetic(e)); }
                // w drops here; no vector of previously decoded rows.
            }
            Ok(Event::End(s)) => break Ok(s),
            Err(e) => break Err(ReplayError::Wire(e)),
        }
    };
    Report{verified:state.count,outcome}
}
fn replay_retained<Rd: Read>(reader: Rd, h: &[Vec<R>], b: &[Vec<R>],
                    binding: &Binding, cap: usize) -> (Report, BigInt) {
    let mut state=match Replay::new(h,b) {
        Ok(s)=>s, Err(e)=>return (Report{verified:0,outcome:Err(ReplayError::Arithmetic(e))},BigInt::one())
    };
    let mut wire=match WireReader::new(reader,h.len(),binding,cap) {
        Ok(w)=>w, Err(e)=>return (Report{verified:0,outcome:Err(ReplayError::Wire(e))},BigInt::one())
    };
    let outcome=loop {
        match wire.next() {
            Ok(Event::Row(w)) => {
                if let Err(e)=state.accept(&w) { break Err(ReplayError::Arithmetic(e)); }
                // w drops here; no vector of previously decoded rows.
            }
            Ok(Event::End(s)) => break Ok(s),
            Err(e) => break Err(ReplayError::Wire(e)),
        }
    };
    (Report{verified:state.count,outcome},state.prev)
}
fn stream(binding:&Binding, rows:&[Witness])->Vec<u8> {
    let mut s=header(2,binding).unwrap();
    for (i,w) in rows.iter().enumerate() { s.extend(encode_row(2,i+1,w).unwrap()); }
    s.push(2); s
}
#[test]
fn incremental_every_cut_and_terminal() {
    let binding=[[11;32];4]; let h=diag(3,5); let b=diag(1,1);
    let s=fixture_stream(&binding);
    let first_end=HEADER+encode_row(2,1,&first(3,1,3)).unwrap().len();
    for cut in 0..s.len() {
        let report=replay(&s[..cut],&h,&b,&binding,MAX_STREAM);
        if cut<HEADER {
            assert_eq!(report,Report{verified:0,outcome:Err(ReplayError::Wire(WireError::Truncated))});
        } else {
            assert_eq!(report,Report{verified:if cut<first_end {0} else if cut<s.len()-1 {1} else {2},outcome:Ok(Stop::Interrupted)});
        }
    }
    assert_eq!(replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),Report{verified:2,outcome:Ok(Stop::Complete)});
    for reason in 1..=4 {
        let mut c=s[..first_end].to_vec(); c.extend([3,reason]);
        assert_eq!(replay(c.as_slice(),&h,&b,&binding,MAX_STREAM),Report{verified:1,outcome:Ok(Stop::Censored(reason))});
    }
    let mut trailing=s.clone(); trailing.push(0);
    assert_eq!(replay(trailing.as_slice(),&h,&b,&binding,MAX_STREAM),Report{verified:2,outcome:Err(ReplayError::Wire(WireError::Encoding))});
    assert_eq!(replay(s.as_slice(),&h,&b,&binding,first_end),Report{verified:1,outcome:Err(ReplayError::Wire(WireError::Cap))});
}
#[test]
fn syntactic_completion_cannot_hide_wrong_arithmetic() {
    let binding=[[0;32];4]; let h=diag(3,5); let b=diag(1,1);
    let bad=stream(&binding,&[first(5,1,5),second(15,5,3)]);
    assert_eq!(replay(bad.as_slice(),&h,&b,&binding,MAX_STREAM),Report{verified:0,outcome:Err(ReplayError::Arithmetic(Error::Minor))});
    let mut bad=second(15,3,5); bad.g=z(1); bad.w=vec![z(0),z(3)];
    bad.x=vec![z(0),z(3)]; bad.degree=45.into();
    let s=stream(&binding,&[first(3,1,3),bad.clone()]);
    assert_eq!(replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),Report{verified:1,outcome:Err(ReplayError::Arithmetic(Error::Content))});
    let mut state=Replay::new(&h,&b).unwrap();
    state.accept(&first(3,1,3)).unwrap();
    assert_eq!(state.accept(&bad),Err(Error::Content));
    assert_eq!(state.count,1); assert_eq!(state.prev,BigInt::from(3));
    state.accept(&second(15,3,5)).unwrap();
    assert_eq!(state.count,2);
}
#[test]
fn signed_and_nonunimodular_replay() {
    let binding=[[7;32];4];
    let h=vec![vec![z(7),r(2,4)],vec![r(-2,-4),z(5)]];
    let w=Witness{delta:7.into(),v:vec![r(-2,-4),z(7)],g:r(1,2),
        w:vec![z(-2),r(-1,-2)],u:vec![r(0,1),z(-1)],h:z(1),
        x:vec![z(-2),r(-1,-2)],t:vec![r(0,1),z(-1)],degree:7.into()};
    let s=stream(&binding,&[first(7,1,7),w.clone()]);
    assert_eq!(replay(s.as_slice(),&h,&diag(1,1),&binding,MAX_STREAM),Report{verified:2,outcome:Ok(Stop::Complete)});
    let mut bad=w; bad.u[0]=r(-1,-1);
    let s=stream(&binding,&[first(7,1,7),bad]);
    assert_eq!(replay(s.as_slice(),&h,&diag(1,1),&binding,MAX_STREAM),Report{verified:1,outcome:Err(ReplayError::Arithmetic(Error::Content))});
    let s=stream(&binding,&[first(27,3,3),second(135,27,5)]);
    assert_eq!(replay(s.as_slice(),&diag(3,5),&diag(3,1),&binding,MAX_STREAM),Report{verified:2,outcome:Ok(Stop::Complete)});
}
#[test]
fn binding_and_arithmetic_cap_fail_closed() {
    let binding=[[0;32];4]; let h=diag(3,5); let b=diag(1,1);
    let s=fixture_stream(&binding);
    for i in 0..4 {
        let mut wrong=binding; wrong[i][0]^=1;
        assert_eq!(replay(s.as_slice(),&h,&b,&wrong,MAX_STREAM),Report{verified:0,outcome:Err(ReplayError::Wire(WireError::Binding))});
    }
    let mut w=second(15,3,5);
    w.g=R(BigInt::one()<<(LIMIT as usize-1),BigInt::zero());
    w.w[1]=z(3);
    let s=stream(&binding,&[first(3,1,3),w]);
    assert_eq!(replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),Report{verified:1,outcome:Err(ReplayError::Arithmetic(Error::Cap))});
}


mod generator {
    include!("support/frame_witness_generator.rs");
    fn diag3(a:i64,b:i64,c:i64)->Vec<Vec<super::R>> {
        vec![vec![super::z(a),super::z(0),super::z(0)],
             vec![super::z(0),super::z(b),super::z(0)],
             vec![super::z(0),super::z(0),super::z(c)]]
    }
    fn complete(h:&[Vec<super::R>],b:&[Vec<super::R>],expected:&[(i64,i64)]) {
        let binding=[[23;32];4]; let mut s=Vec::new();
        assert_eq!(generate(&mut s,h,b,&binding,CORE,MATRIX_PAYLOAD,MAX_STREAM),Ok(Stop::Complete));
        assert_eq!(super::replay(s.as_slice(),h,b,&binding,MAX_STREAM),
            super::Report{verified:expected.len(),outcome:Ok(Stop::Complete)});
        let mut rd=super::WireReader::new(s.as_slice(),h.len(),&binding,MAX_STREAM).unwrap();
        for &(d,deg) in expected {
            match rd.next().unwrap() {
                super::Event::Row(w)=>{assert_eq!(w.delta,BigInt::from(d));assert_eq!(w.degree,BigInt::from(deg));}
                _=>panic!("missing row"),
            }
        }
        assert!(matches!(rd.next().unwrap(),super::Event::End(Stop::Complete)));
    }
    #[test]
    fn dense_three_step_exact_control() {
        let h=vec![vec![super::z(3),super::z(2),super::z(0)],
                   vec![super::z(2),super::z(5),super::z(2)],
                   vec![super::z(0),super::z(2),super::z(3)]];
        complete(&h,&diag3(1,1,1),&[(3,3),(11,33),(21,231)]);
    }
    #[test]
    fn nonrational_three_step_exact_control() {
        let b=vec![vec![super::z(1),super::r(0,1),super::z(1)],
                   vec![super::z(0),super::z(1),super::r(0,1)],
                   vec![super::z(0),super::z(0),super::z(1)]];
        complete(&diag3(3,5,7),&b,&[(3,3),(15,5),(105,7)]);
    }
    fn suffix_censor(h:Vec<Vec<super::R>>,limit:u64,budget:usize,count:usize,code:u8) {
        let b=diag3(1,1,1);let binding=[[24;32];4];
        let mut g=Generator::new(&h,&b,limit,budget).unwrap();
        for i in 0..count {
            g.witness().unwrap();
            if i+1<count {g.advance().unwrap();}
        }
        assert_eq!(censor_code(&g.advance().unwrap_err()),Some(code));
        let mut s=Vec::new();
        assert_eq!(generate(&mut s,&h,&b,&binding,limit,budget,MAX_STREAM),Ok(Stop::Censored(code)));
        assert_eq!(super::replay(s.as_slice(),&h,&b,&binding,MAX_STREAM),
            super::Report{verified:count,outcome:Ok(Stop::Censored(code))});
        let mut full=Vec::new();
        assert_eq!(generate(&mut full,&h,&b,&binding,CORE,MATRIX_PAYLOAD,MAX_STREAM),Ok(Stop::Complete));
        assert_eq!(super::replay(full.as_slice(),&h,&b,&binding,MAX_STREAM),
            super::Report{verified:3,outcome:Ok(Stop::Complete)});
        assert_eq!(&s[..s.len()-2],&full[..s.len()-2]);
    }
    #[test]
    fn suffix_arithmetic_caps_after_one_and_two_rows() {
        suffix_censor(diag3(3,5,7),3,MATRIX_PAYLOAD,1,1);
        suffix_censor(diag3(1,3,15),4,MATRIX_PAYLOAD,2,1);
    }
    #[test]
    fn suffix_matrix_payload_cap_after_one_row() {
        suffix_censor(diag3(3,87,1),CORE,3,1,4);
    }
}




// Candidate input adapter; pins must come from independent trusted custody.
// Not determinant proof, external process-status verification or target admission.
mod custody {
    use super::*;
    use std::io::Write;
    use std::process::{Command, Stdio};
    const H_MAX: usize = 4_052_012;
    const B_MAX: usize = 8 * 1024 * 1024; // candidate canonical byte cap
    const META_MAX: usize = 4 * 1024 * 1024; // candidate cap per metadata object
    #[derive(Debug, PartialEq, Eq)]
    enum AuthError { Cap, Shape, Encoding, Digest(usize), Hash }
    type AResult<T> = Result<T, AuthError>;

    fn hex(s: &str) -> AResult<[u8;32]> {
        if s.len()!=64 || !s.bytes().all(|c|c.is_ascii_digit() || (b'a'..=b'f').contains(&c)) {
            return Err(AuthError::Hash);
        }
        let mut out=[0;32];
        for i in 0..32 {
            out[i]=u8::from_str_radix(&s[2*i..2*i+2],16).map_err(|_|AuthError::Hash)?;
        }
        Ok(out)
    }
    // Same GNU sha256sum dependency as the existing target binding driver.
    // In the approved runner PATH and executable provenance must be trusted.
    // A failed writer still closes stdin and reaps the child.
    fn digest(write: impl FnOnce(&mut dyn Write)->AResult<()>) -> AResult<[u8;32]> {
        let mut child=Command::new("sha256sum").arg("-")
            .stdin(Stdio::piped()).stdout(Stdio::piped()).spawn().map_err(|_|AuthError::Hash)?;
        let result={
            let mut input=child.stdin.take().expect("piped stdin");
            write(&mut input)
        };
        let output=child.wait_with_output().map_err(|_|AuthError::Hash)?;
        result?;
        if !output.status.success() { return Err(AuthError::Hash); }
        let s=std::str::from_utf8(&output.stdout).map_err(|_|AuthError::Hash)?;
        let hash=s.strip_suffix("  -\n").ok_or(AuthError::Hash)?;
        hex(hash)
    }
    fn raw(bytes:&[u8],cap:usize)->AResult<[u8;32]> {
        if bytes.len()>cap { return Err(AuthError::Cap); }
        digest(|w|w.write_all(bytes).map_err(|_|AuthError::Hash))
    }
    fn verify(actual:[u8;32], expected:&Binding, field:usize)->AResult<()> {
        if actual!=expected[field] { Err(AuthError::Digest(field)) } else { Ok(()) }
    }
    fn integer(s:&str)->AResult<BigInt> {
        let d=s.strip_prefix('-').unwrap_or(s);
        if d.len()>121 { return Err(AuthError::Cap); }
        if d.is_empty() || !d.bytes().all(|c|c.is_ascii_digit()) ||
            (d.len()>1 && d.starts_with('0')) || s=="-0" { return Err(AuthError::Encoding); }
        let x=s.parse::<BigInt>().map_err(|_|AuthError::Encoding)?;
        if x.bits()>400 { return Err(AuthError::Cap); }
        Ok(x)
    }
    // Exactly the bounded H bytes whose digest was checked; no pathname reopen.
    // Accept the old driver's whitespace separation but enforce shape before
    // each push. The raw H digest includes the original separators.
    fn parse_h(bytes:&[u8],n:usize)->AResult<Vec<Vec<R>>> {
        if bytes.len()>H_MAX { return Err(AuthError::Cap); }
        if n==0 || n>DIM { return Err(AuthError::Shape); }
        let s=std::str::from_utf8(bytes).map_err(|_|AuthError::Encoding)?;
        let mut h=Vec::with_capacity(n);
        for line in s.lines() {
            if h.len()==n { return Err(AuthError::Shape); }
            let mut row=Vec::with_capacity(n);
            for cell in line.split_ascii_whitespace() {
                if row.len()==n { return Err(AuthError::Shape); }
                let (a,b)=cell.split_once(',').ok_or(AuthError::Encoding)?;
                row.push(R(integer(a)?,integer(b)?));
            }
            if row.len()!=n { return Err(AuthError::Shape); }
            h.push(row);
        }
        if h.len()!=n { return Err(AuthError::Shape); }
        Ok(h)
    }
    // Canonical row-major signed decimal pairs, spaces, LF per row; fixed n
    // from the trusted contract. Reject large coefficients before decimal
    // conversion; actual target B has weighted size <=476, far below 400 bits.
    fn ordered_b(b:&[Vec<R>],n:usize,cap:usize)->AResult<[u8;32]> {
        if n==0 || n>DIM || b.len()!=n || b.iter().any(|row|row.len()!=n) {
            return Err(AuthError::Shape);
        }
        if cap>B_MAX { return Err(AuthError::Cap); }
        if b.iter().flatten().any(|x|x.0.bits().max(x.1.bits())>400) {
            return Err(AuthError::Cap);
        }
        digest(|w|{
            let mut used=0usize;
            let mut emit=|s:&[u8]|->AResult<()> {
                used=used.checked_add(s.len()).ok_or(AuthError::Cap)?;
                if used>cap { return Err(AuthError::Cap); }
                w.write_all(s).map_err(|_|AuthError::Hash)
            };
            for row in b {
                for (j,x) in row.iter().enumerate() {
                    if j!=0 { emit(b" ")?; }
                    emit(x.0.to_string().as_bytes())?;
                    emit(b",")?;
                    emit(x.1.to_string().as_bytes())?;
                }
                emit(b"\n")?;
            }
            Ok(())
        })
    }
    // Borrow the very same B used by replay; H is owned by this call and parsed
    // from the authenticated byte slice. Authentication happens before the
    // reader is touched. An Ok(Report) is still only arithmetic replay evidence.
    fn authenticated<Rd:Read>(reader:Rd,h_bytes:&[u8],b:&[Vec<R>],
        receipt:&[u8],manifest:&[u8],n:usize,pins:&Binding,cap:usize)->AResult<Report> {
        verify(raw(h_bytes,H_MAX)?,pins,0)?;
        verify(ordered_b(b,n,B_MAX)?,pins,1)?;
        verify(raw(receipt,META_MAX)?,pins,2)?;
        verify(raw(manifest,META_MAX)?,pins,3)?;
        let h=parse_h(h_bytes,n)?;
        Ok(replay(reader,&h,b,pins,cap))
    }

    const H:&[u8]=b"3,0 0,0\n0,0 5,0\n";
    const RECEIPT:&[u8]=b"det=15\n"; // synthetic, not determinant certification
    const A:&[u8]=b"control-A\n";
    const B:&[u8]=b"control-B\n";
    fn pins(alt:bool)->Binding {
        [
            hex("9199001282bafc981123d1f7651720d586e9a5a5e9832efaacfef3f1335444e7").unwrap(),
            hex(if alt {"6469abef8c225c9fcdc9e0bd1365cda0ef45ffc21328ab5986e98ced6741be6a"}
                else {"56281afe2cc68fe682bf31a7c48e5361479bc4cd7865c5352aa35d948a39e8ec"}).unwrap(),
            hex("9d14a110081dca9511b3b4f2ceea493cf38340a137183ac7df8068cada7d22b1").unwrap(),
            hex(if alt {"573775c8ad8ddc3cfbec977f57fb7e8134d98345dad9b6e9007cb3b936771cf8"}
                else {"5bcb164b83d92024c2bfd896762b27d812b0fab12abd2044b996946fd688336d"}).unwrap(),
        ]
    }
    fn alternative()->Vec<Vec<R>> { vec![vec![z(1),z(0)],vec![z(2),z(1)]] }
    fn alt_stream(binding:&Binding)->Vec<u8> {
        let a=Witness{delta:23.into(),v:vec![z(1)],g:z(1),w:vec![z(1)],u:vec![z(1)],
            h:z(1),x:vec![z(1),z(2)],t:vec![z(1),z(0)],degree:23.into()};
        let b=Witness{delta:15.into(),v:vec![z(-10),z(23)],g:z(1),w:vec![z(-10),z(23)],
            u:vec![z(-7),z(-3)],h:z(1),x:vec![z(-10),z(3)],t:vec![z(-1),z(-3)],degree:345.into()};
        stream(binding,&[a,b])
    }
    struct Unread;
    impl Read for Unread {
        fn read(&mut self,_:&mut[u8])->io::Result<usize> { panic!("read before authentication") }
    }
    #[test]
    fn actual_ordered_lift_substitution() {
        let p=pins(false);let q=pins(true);let b=alternative();
        let baseline=fixture_stream(&p);
        let forged=alt_stream(&p);
        assert_eq!(replay(forged.as_slice(),&diag(3,5),&b,&p,MAX_STREAM),
            Report{verified:2,outcome:Ok(Stop::Complete)});
        assert_eq!(authenticated(Unread,H,&b,RECEIPT,A,2,&p,MAX_STREAM),Err(AuthError::Digest(1)));
        assert_eq!(authenticated(forged.as_slice(),H,&b,RECEIPT,A,2,&p,MAX_STREAM),Err(AuthError::Digest(1)));
        assert_eq!(authenticated(baseline.as_slice(),H,&diag(1,1),RECEIPT,A,2,&p,MAX_STREAM),
            Ok(Report{verified:2,outcome:Ok(Stop::Complete)}));
        let honest_alt=alt_stream(&q);
        assert_eq!(authenticated(honest_alt.as_slice(),H,&b,RECEIPT,B,2,&q,MAX_STREAM),
            Ok(Report{verified:2,outcome:Ok(Stop::Complete)}));
        assert_eq!(authenticated(forged.as_slice(),H,&diag(1,1),RECEIPT,A,2,&p,MAX_STREAM),
            Ok(Report{verified:0,outcome:Err(ReplayError::Arithmetic(Error::Minor))}));
    }
    #[test]
    fn actual_input_bytes_and_torn_terminal() {
        let p=pins(false);let b=diag(1,1);let s=fixture_stream(&p);
        assert_eq!(authenticated(Unread,b"3,0 0,0\n0,0 7,0\n",&b,RECEIPT,A,2,&p,MAX_STREAM),Err(AuthError::Digest(0)));
        assert_eq!(authenticated(Unread,H,&b,b"det=16\n",A,2,&p,MAX_STREAM),Err(AuthError::Digest(2)));
        assert_eq!(authenticated(Unread,H,&b,RECEIPT,B,2,&p,MAX_STREAM),Err(AuthError::Digest(3)));
        assert_eq!(authenticated(&s[..s.len()-1],H,&b,RECEIPT,A,2,&p,MAX_STREAM),
            Ok(Report{verified:2,outcome:Ok(Stop::Interrupted)}));
    }
    #[test]
    fn canonical_and_cap_controls() {
        assert_eq!(raw(b"abc",3).unwrap(),hex("ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad").unwrap());
        assert_eq!(raw(b"abc",2),Err(AuthError::Cap));
        let b=diag(1,1);
        assert_eq!(ordered_b(&b,2,16).unwrap(),pins(false)[1]);
        assert_eq!(ordered_b(&b,2,15),Err(AuthError::Cap));
        assert_eq!(ordered_b(&b,1,16),Err(AuthError::Shape));
        for bad in [b"01,0\n".as_slice(),b"-0,0\n",b"1,+0\n",b"1,0 0,0\n"] {
            assert!(parse_h(bad,1).is_err());
        }
        let nonrational=vec![vec![r(-1,-2)]];
        assert_eq!(ordered_b(&nonrational,1,6).unwrap(),raw(b"-1,-2\n",6).unwrap());
    }
    // Replacement control, NOT recovered source. Parent observation is synthetic;
    // real process supervision and trusted executable provenance remain separate.
    #[derive(Clone,Copy,Debug,PartialEq,Eq)]
    enum Observed { Exit(i32), Signal(i32), Timeout }
    struct Parent { arm:u8, exe:[u8;32], len:usize, hash:[u8;32], status:Observed }
    #[derive(Debug,PartialEq,Eq)]
    enum Boundary { Complete, InternalCensor, ExternalCensor, Interrupted, Rejected, DeterminantMismatch }
    #[derive(Debug,PartialEq,Eq)]
    struct Integrated { count:usize, minor:BigInt, boundary:Boundary }
    fn integrated(bytes:&[u8], h_bytes:&[u8], b:&[Vec<R>], receipt:&[u8],
        manifest:&[u8], n:usize, pins:&Binding, arm:u8, exe:[u8;32],
        expected_det:&BigInt, parent:&Parent)->AResult<Integrated> {
        // Hash all bytes, not merely the prefix consumed by the verifier.
        if bytes.len()>MAX_STREAM { return Err(AuthError::Cap); }
        if parent.arm!=arm || parent.exe!=exe || parent.len!=bytes.len() ||
            parent.hash!=raw(bytes,MAX_STREAM)? {return Err(AuthError::Hash);}
        verify(raw(h_bytes,H_MAX)?,pins,0)?;
        verify(ordered_b(b,n,B_MAX)?,pins,1)?;
        verify(raw(receipt,META_MAX)?,pins,2)?;
        verify(raw(manifest,META_MAX)?,pins,3)?;
        let h=parse_h(h_bytes,n)?;
        let (report,minor)=replay_retained(bytes,&h,b,pins,MAX_STREAM);
        let boundary=if report.outcome.is_err() { Boundary::Rejected }
        else if report.verified==n && &minor!=expected_det {Boundary::DeterminantMismatch}
        else { match (report.outcome,parent.status) {
            (Ok(Stop::Complete),Observed::Exit(0)) if report.verified==n=>Boundary::Complete,
            (Ok(Stop::Censored(_)),Observed::Exit(0))=>Boundary::InternalCensor,
            (Ok(_),Observed::Timeout)=>Boundary::ExternalCensor,
            _=>Boundary::Interrupted,
        }};
        Ok(Integrated{count:report.verified,minor,boundary})
    }
    fn parent(bytes:&[u8],status:Observed)->Parent {
        Parent{arm:0,exe:[42;32],len:bytes.len(),hash:raw(bytes,MAX_STREAM).unwrap(),status}
    }
    fn check(bytes:&[u8],status:Observed,det:i64)->Integrated {
        integrated(bytes,H,&diag(1,1),RECEIPT,A,2,&pins(false),0,[42;32],
            &det.into(),&parent(bytes,status)).unwrap()
    }
    #[test]
    fn full_minor_and_status() {
        let s=fixture_stream(&pins(false));
        assert_eq!(check(&s,Observed::Exit(0),15),Integrated{count:2,minor:15.into(),boundary:Boundary::Complete});
        assert_eq!(check(&s,Observed::Exit(0),21).boundary,Boundary::DeterminantMismatch);
        let mut c=s[..s.len()-1].to_vec();c.extend([3,1]);
        assert_eq!(check(&c,Observed::Exit(0),15),Integrated{count:2,minor:15.into(),boundary:Boundary::InternalCensor});
        assert_eq!(check(&s,Observed::Exit(7),15).boundary,Boundary::Interrupted);
        assert_eq!(check(&s,Observed::Signal(9),15).boundary,Boundary::Interrupted);
    }
    #[test]
    fn prefix_and_full_hash() {
        let p=pins(false);let s=fixture_stream(&p);
        let cut=HEADER+encode_row(2,1,&first(3,1,3)).unwrap().len();
        assert_eq!(check(&s[..cut],Observed::Timeout,15),Integrated{count:1,minor:3.into(),boundary:Boundary::ExternalCensor});
        let bad=stream(&p,&[first(3,1,3),second(21,3,7)]);
        assert_eq!(check(&bad,Observed::Exit(0),15),Integrated{count:1,minor:3.into(),boundary:Boundary::Rejected});
        let mut trail=s.clone();trail.extend([0,1,2]);
        assert_eq!(check(&trail,Observed::Exit(0),15),Integrated{count:2,minor:15.into(),boundary:Boundary::Rejected});
        let observed=parent(&trail,Observed::Exit(0));*trail.last_mut().unwrap()^=1;
        assert!(integrated(&trail,H,&diag(1,1),RECEIPT,A,2,&p,0,[42;32],&15.into(),&observed).is_err());
    }
    #[test]
    fn external_pins() {
        let p=pins(false);let s=fixture_stream(&p);let observed=parent(&s,Observed::Exit(0));
        assert!(integrated(&s,H,&diag(1,1),RECEIPT,A,2,&p,1,[42;32],&15.into(),&observed).is_err());
        assert!(integrated(&s,H,&diag(1,1),RECEIPT,A,2,&p,0,[43;32],&15.into(),&observed).is_err());
        assert!(integrated(&s,H,&alternative(),RECEIPT,A,2,&p,0,[42;32],&15.into(),&observed).is_err());
        assert!(integrated(&s,H,&diag(1,1),RECEIPT,B,2,&p,0,[42;32],&15.into(),&observed).is_err());
    }

}
