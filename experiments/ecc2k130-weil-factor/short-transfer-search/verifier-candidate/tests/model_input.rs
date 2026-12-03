//! Frozen archive input transport qualification only. Not a general JSON parser.
//! Whole-file Git blob pins are checked by qualify.sh before this test.
//! The narrow reader accepts only a unique literal key and the expected integer-array
//! shape, and never converts through f64. No arithmetic certificate is replayed.
use num_bigint::BigInt;

struct Reader<'a> { rest: &'a str }
type Result<T> = std::result::Result<T, &'static str>;

impl<'a> Reader<'a> {
    fn ws(&mut self) {
        self.rest = self.rest.trim_start_matches(|c| matches!(c, ' ' | '\n' | '\r' | '\t'));
    }
    fn expect(&mut self, c: char) -> Result<()> {
        self.ws();
        self.rest = self.rest.strip_prefix(c).ok_or("unexpected delimiter")?;
        Ok(())
    }
    fn integer(&mut self) -> Result<BigInt> {
        self.ws();
        let b = self.rest.as_bytes();
        let start = usize::from(b.first() == Some(&b'-'));
        let mut end = start;
        while b.get(end).is_some_and(u8::is_ascii_digit) { end += 1; }
        if end == start || (b[start] == b'0' && end > start + 1) {
            return Err("noncanonical integer token");
        }
        let val = self.rest[..end].parse::<BigInt>().map_err(|_| "integer parse failure")?;
        self.rest = &self.rest[end..];
        Ok(val)
    }
    fn row(&mut self, len: usize) -> Result<Vec<BigInt>> {
        self.expect('[')?;
        let mut out = Vec::with_capacity(len);
        for i in 0..len {
            if i != 0 { self.expect(',')?; }
            out.push(self.integer()?);
        }
        self.expect(']')?;
        Ok(out)
    }
    fn boundary(&mut self) -> Result<()> {
        self.ws();
        if matches!(self.rest.as_bytes().first(), Some(b',') | Some(b'}')) {
            Ok(())
        } else { Err("unexpected array boundary") }
    }
}
fn field<'a>(raw: &'a str, key: &str) -> Result<Reader<'a>> {
    let quoted = format!("\"{}\"", key);
    let mut hits = raw.match_indices(quoted.as_str());
    let (i, _) = hits.next().ok_or("missing literal key")?;
    if hits.next().is_some() { return Err("duplicate literal key"); }
    let mut r = Reader { rest: &raw[i + quoted.len()..] };
    r.expect(':')?;
    Ok(r)
}
fn row_field(raw: &str, key: &str, n: usize) -> Result<Vec<BigInt>> {
    let mut r = field(raw, key)?;
    let out = r.row(n)?;
    r.boundary()?;
    Ok(out)
}
fn matrix_field(raw: &str, key: &str, n: usize) -> Result<[Vec<BigInt>; 2]> {
    let mut r = field(raw, key)?;
    r.expect('[')?;
    let a = r.row(n)?;
    r.expect(',')?;
    let b = r.row(n)?;
    r.expect(']')?;
    r.boundary()?;
    Ok([a,b])
}
// Transport checksum only; not an authenticity or collision-resistance claim.
fn fingerprint(row: &[BigInt]) -> u64 {
    let mut h = 0xcbf29ce484222325_u64;
    for x in row {
        for b in x.to_string().bytes().chain(std::iter::once(b'\n')) {
            h = (h ^ u64::from(b)).wrapping_mul(0x100000001b3);
        }
    }
    h
}
const MODEL: &str = include_str!("../../../explicit_ppav.json");
const POLY: &str = include_str!("../../../P_A.json");

#[test]
fn frozen_model_and_polynomial_transport() {
    let g = row_field(MODEL, "generator_numerator", 260).unwrap();
    let u = matrix_field(MODEL, "unit_coefficients_1_alpha_over_zeta", 130).unwrap();
    let m = matrix_field(MODEL, "m_numerator_coefficients_1_alpha_over_zeta", 130).unwrap();
    let p = row_field(POLY, "P_A_coeffs_low_to_high", 261).unwrap();
    assert_eq!(fingerprint(&g), 0x17c4be2343cb1fd6);
    assert_eq!(fingerprint(&u[0]), 0xebdbc8c18de4286c);
    assert_eq!(fingerprint(&u[1]), 0x97066169903b8f0a);
    assert_eq!(fingerprint(&m[0]), 0x8292327d3485f7f0);
    assert_eq!(fingerprint(&m[1]), 0x91eb131a686b9992);
    assert_eq!(fingerprint(&p), 0x75ebfd9c8744c6a3);
    assert_eq!(g[1].to_string(), "24041921181457709495");
    assert_eq!(u[0][0].to_string(), "437757780494337091951988197658988350132737717997465355587049346062029111324172260417750806326929091768161885455208692");
    assert_eq!(p[260], BigInt::from(1));
}

#[test]
fn rejects_invalid_token_and_shape() {
    for bad in [
        r#"{"k":[1.0]}"#, r#"{"k":[1e2]}"#, r#"{"k":["1"]}"#,
        r#"{"k":[+1]}"#, r#"{"k":[01]}"#, r#"{"k":[-]}"#,
        r#"{"k":[1,2]}"#, r#"{"k":[]}"#, r#"{"k":[1,]}"#,
        r#"{"k":[1],"k":[2]}"#, r#"{"k":[1]junk}"#,
    ] { assert!(row_field(bad, "k", 1).is_err(), "{bad}"); }
    assert!(row_field(r#"{"other":[1]}"#, "k", 1).is_err());
    assert!(matrix_field(r#"{"k":[[1,2],[3]]}"#, "k", 2).is_err());
    assert!(matrix_field(r#"{"k":[[1],[2],[3]]}"#, "k", 1).is_err());
    assert_eq!(row_field(r#"{"k":[-1,0,2]}"#, "k", 3).unwrap(),
               vec![BigInt::from(-1), BigInt::from(0), BigInt::from(2)]);
}

#[test]
fn rounded_input_and_row_swap_are_detected() {
    // A valid JSON integer may be numerically wrong; grammar alone cannot tell.
    let bad = MODEL.replacen("24041921181457709495", "24041921181457711104", 1);
    let g = row_field(&bad, "generator_numerator", 260).unwrap();
    assert_eq!(g[1].to_string(), "24041921181457711104");
    assert_ne!(fingerprint(&g), 0x17c4be2343cb1fd6);
    let u = matrix_field(MODEL, "unit_coefficients_1_alpha_over_zeta", 130).unwrap();
    assert_ne!(fingerprint(&u[1]), 0xebdbc8c18de4286c);
}


// Candidate archived replay: pinned original model, not a new search.
// Archive Git blobs: U0 f4aad02cd218fd8eeef3df907d2446cc1f084162,
// U1 37d26e9eef61192fc6ce497bc8efd436d1e625e3,
// F0 1e7b72156a9ca303241f769dbec7db439073da56,
// F1 3c507fecb13b2c107be308208a76ce2749dd5366,
// C 70d19f1b5cecc056c67b3a380a350462a2314ecb.
// These tests are an unexecuted integration candidate.
use short_transfer_quadratic_kernel_controls::{Q, member, divide_f_minus_one,
    degree_pairing::pinned_degree};
const U0: &str = include_str!("../../UNIT_RESULT.json");
const U1: &str = include_str!("../../UNIT_RESULT_FLAG1.json");
const F0: &str = include_str!("../../FULL_RESULT.json");
const F1: &str = include_str!("../../FULL_RESULT_FLAG1.json");
const C: &str = include_str!("../../CONTROLS.json");

fn scalar(raw: &str, key: &str) -> Result<BigInt> {
    let mut rd = field(raw, key)?;
    let x = rd.integer()?;
    rd.boundary()?;
    Ok(x)
}
fn quoted_row(raw: &str, key: &str, len: usize) -> Result<Vec<BigInt>> {
    let mut rd = field(raw, key)?;
    rd.expect('[')?;
    let mut out = Vec::with_capacity(len);
    for i in 0..len {
        if i != 0 { rd.expect(',')?; }
        rd.expect('"')?;
        let tail = rd.rest;
        let end = tail.find('"').ok_or("unclosed integer string")?;
        let token = &tail[..end];
        let mut local = Reader { rest: token };
        let n = local.integer()?;
        if !local.rest.is_empty() || n.to_string() != token {
            return Err("noncanonical decimal string");
        }
        rd.rest = &tail[end+1..];
        out.push(n);
    }
    rd.expect(']')?;
    rd.boundary()?;
    Ok(out)
}
fn paired(v: &[BigInt]) -> Vec<Q> {
    assert_eq!(v.len(),260);
    (0..130).map(|i| Q(v[i].clone(),v[130+i].clone())).collect()
}
fn rows(a: &[Vec<BigInt>;2]) -> Vec<Q> {
    assert_eq!(a[0].len(),130);
    assert_eq!(a[1].len(),130);
    (0..130).map(|i| Q(a[0][i].clone(),a[1][i].clone())).collect()
}
fn product(a: &[Q], b: &[Q]) -> Vec<Q> {
    assert_eq!(a.len(),130);
    assert_eq!(b.len(),130);
    let mut c = vec![Q::int(0);131];
    for (i,x) in a.iter().enumerate() {
        for (j,y) in b.iter().enumerate() {
            let k = (i+j)%131;
            c[k] = c[k].add(&x.mul(y));
        }
    }
    (0..130).map(|i| c[i].sub(&c[130])).collect()
}
fn rem(a: &BigInt,p: &BigInt) -> BigInt { ((a%p)+p)%p }
fn action(n: &[Q], a: &BigInt, z: &BigInt, r: &BigInt) -> BigInt {
    n.iter().rev().fold(BigInt::from(0), |t,x| rem(&(t*z+&x.0+a*&x.1),r))
}
fn scaled(n: &[Q]) -> Vec<Q> { n.iter().map(|x| x.mul(&Q::int(263))).collect() }

#[test]
fn archive_decimal_strings_and_scalar_negative_controls() {
    for bad in [r#"{"k":["01"]}"#,r#"{"k":[" 1"]}"#,r#"{"k":["1 "]}"#,
                r#"{"k":["1e2"]}"#,r#"{"k":["-0"]}"#,r#"{"k":[1]}"#,
                r#"{"k":["1","2"]}"#,r#"{"k":["1"],"k":["2"]}"#] {
        assert!(quoted_row(bad,"k",1).is_err(),"{bad}");
    }
    assert_eq!(quoted_row(r#"{"k":["-1","0","9007199254740993"]}"#,"k",3)
        .unwrap()[2].to_string(),"9007199254740993");
    for bad in [r#"{"k":1.5}"#,r#"{"k":1e2}"#,r#"{"k":"1"}"#] {
        assert!(scalar(bad,"k").is_err(),"{bad}");
    }
    assert_eq!(scalar(r#"{"k":9007199254740993}"#,"k").unwrap().to_string(),"9007199254740993");
}

#[test]
fn frozen_archived_degree_and_action_replay() {
    // Bind W=131*u*m to original ppav, not the search preconditioner.
    assert_eq!(scalar(MODEL,"m_denominator").unwrap(),BigInt::from(131));
    let u = rows(&matrix_field(MODEL,"unit_coefficients_1_alpha_over_zeta",130).unwrap());
    let m = rows(&matrix_field(MODEL,"m_numerator_coefficients_1_alpha_over_zeta",130).unwrap());
    let w = product(&u,&m);
    let g = row_field(MODEL,"generator_numerator",260).unwrap();
    let d = BigInt::from(263);
    assert_eq!(g[0],BigInt::from(1));
    assert!(member(&paired(&g)));
    let r = scalar(C,"target_order").unwrap();
    let a = scalar(C,"alpha_mod_target").unwrap();
    let z = scalar(C,"zeta_mod_target").unwrap();
    assert_eq!(rem(&(&a*&a+&a+BigInt::from(2)),&r),BigInt::from(0));
    assert_eq!(rem(&(&a*&z),&r),BigInt::from(1));
    assert_eq!(z.modpow(&BigInt::from(131),&r),BigInt::from(1));
    assert_ne!(z,BigInt::from(1));

    let mut one = vec![Q::int(0);130]; one[0] = Q::int(1);
    let mut alpha = one.clone(); alpha[0] = Q::pair(0,1);
    let mut zero = vec![Q::int(0);130]; zero[0] = Q::int(-1); zero[1] = Q::pair(0,1);
    for (v,key) in [(&one,"q_one"),(&alpha,"q_alpha"),(&zero,"q_frobenius_minus_one")] {
        assert_eq!(pinned_degree(&scaled(v),&w),Some(scalar(C,key).unwrap()),"{key}");
    }
    assert_eq!(action(&one,&a,&z,&r),BigInt::from(1));
    assert_eq!(action(&zero,&a,&z,&r),BigInt::from(0));
    assert!(divide_f_minus_one(&scaled(&zero)).is_some());

    let uk = "best_good_coefficients_1_alpha_over_zeta";
    let fk = "best_good_numerator_over_263_1_alpha_over_zeta";
    let uv = quoted_row(U0,uk,260).unwrap();
    let fv = quoted_row(F0,fk,260).unwrap();
    assert_eq!(uv,quoted_row(U1,uk,260).unwrap());
    assert_eq!(fv,quoted_row(F1,fk,260).unwrap());
    for raw in [U0,U1] {
        for (key,expected) in [("target_order",&r),("alpha_mod_target",&a),("zeta_mod_target",&z)] {
            assert_eq!(&scalar(raw,key).unwrap(),expected);
        }
        assert_eq!(scalar(raw,"best_good_degree").unwrap(),BigInt::from(1163));
        let v=paired(&uv);
        let n=scaled(&v);
        assert!(member(&n));
        assert_eq!(pinned_degree(&n,&w),Some(BigInt::from(1163)));
        assert_eq!(action(&v,&a,&z,&r),scalar(raw,"best_good_target_residue").unwrap());
        assert_ne!(action(&v,&a,&z,&r),BigInt::from(0));
        assert!(divide_f_minus_one(&n).is_none());
    }
    for raw in [F0,F1] {
        let n=paired(&fv);
        assert_eq!(scalar(raw,"hom_lattice_index_over_O_K").unwrap(),d);
        assert_eq!(scalar(raw,"best_good_degree").unwrap(),BigInt::from(1163));
        assert!(member(&n));
        assert!(fv.iter().all(|x| x%&d==BigInt::from(0)));
        assert_eq!(pinned_degree(&n,&w),Some(BigInt::from(1163)));
        let recorded=scalar(raw,"best_good_target_residue").unwrap();
        assert_ne!(recorded,BigInt::from(0));
        assert_eq!(action(&n,&a,&z,&r),rem(&(&d*&recorded),&r));
        assert!(divide_f_minus_one(&n).is_none());
        let mut corrupt=n.clone(); corrupt[1].0+=BigInt::from(1);
        assert!(!member(&corrupt));
        assert_eq!(pinned_degree(&corrupt,&w),None);
    }
}


// Fractional degree regression candidate, 2026-12-02, PR #268.
// Frozen model and existing lib.rs fractional controls; no search or randomness.
// Distinct contraction order: multiply W*n, then apply the tridiagonal Cartan matrix.
fn cartan_degree_control(n: &[Q], w: &[Q]) -> BigInt {
    let wn = product(w,n);
    let mut s = BigInt::from(0);
    for i in 0..n.len() {
        let mut v = wn[i].mul(&Q::int(2));
        if i > 0 { v = v.sub(&wn[i-1]); }
        if i+1 < n.len() { v = v.sub(&wn[i+1]); }
        s += &n[i].0 * (&v.0 - &v.1) + BigInt::from(2) * &n[i].1 * &v.1;
    }
    let den = BigInt::from(131u64*263*263);
    assert_eq!(&s % &den, BigInt::from(0), "nonintegral direct degree");
    assert!(s > BigInt::from(0));
    s / den
}

#[test]
fn frozen_fractional_positive_degree_and_scaling() {
    let u = rows(&matrix_field(MODEL,"unit_coefficients_1_alpha_over_zeta",130).unwrap());
    let m = rows(&matrix_field(MODEL,"m_numerator_coefficients_1_alpha_over_zeta",130).unwrap());
    let w = product(&u,&m);
    let g = paired(&row_field(MODEL,"generator_numerator",260).unwrap());
    let d = BigInt::from(263);
    // Reuse the published membership/valuation regression fixture.
    let mut ui = 1i64;
    let frac: Vec<_> = (0..130).map(|_| {
        let x = Q::pair(ui,62*ui%263); ui = (1+18*ui)%263; x
    }).collect();
    let zero = short_transfer_quadratic_kernel_controls::f_minus_one(&frac);
    let mut good = zero.clone(); good[0].0 += &d;
    for (name,n) in [("generator",g),("prior_zero_action",zero),("prior_nonzero_action",good)] {
        assert!(member(&n),"{name}");
        assert_ne!(&n[0].0 % &d,BigInt::from(0),"{name}: not fractional");
        let expected = cartan_degree_control(&n,&w);
        assert_eq!(pinned_degree(&n,&w),Some(expected.clone()),"{name}");
        let integral = scaled(&n);
        assert_eq!(pinned_degree(&integral,&w),Some(expected*&d*&d),"{name}: scaling");
        let mut corrupt = n.clone(); corrupt[1].0 += BigInt::from(1);
        assert!(!member(&corrupt));
        assert_eq!(pinned_degree(&corrupt,&w),None);
    }
}


// Model-bound acceptance harness candidate. The trust anchor is the original
// embedded MODEL/C bytes, with their immutable Git blob pins checked by
// qualify.sh. This is test scope, not a general-purpose certificate API.
// Exact byte equality is intentional: no alternate JSON serialization,
// floating-point conversion, or externally supplied W enters acceptance.
struct FrozenAcceptance {
    w: Vec<Q>,
    r: BigInt,
    a: BigInt,
    z: BigInt,
}
impl FrozenAcceptance {
    fn load(raw_model: &str, raw_controls: &str) -> Result<Self> {
        if raw_model != MODEL || raw_controls != C {
            return Err("unbound model or controls");
        }
        if scalar(raw_model, "m_denominator")? != BigInt::from(131) {
            return Err("wrong polarization denominator");
        }
        let u = rows(&matrix_field(raw_model,"unit_coefficients_1_alpha_over_zeta",130)?);
        let m = rows(&matrix_field(raw_model,"m_numerator_coefficients_1_alpha_over_zeta",130)?);
        let r = scalar(raw_controls,"target_order")?;
        let a = scalar(raw_controls,"alpha_mod_target")?;
        let z = scalar(raw_controls,"zeta_mod_target")?;
        if r <= BigInt::from(263)
            || rem(&(&a*&a+&a+BigInt::from(2)),&r) != BigInt::from(0)
            || rem(&(&a*&z),&r) != BigInt::from(1)
            || z == BigInt::from(1)
            || z.modpow(&BigInt::from(131),&r) != BigInt::from(1) {
            return Err("wrong target parameters");
        }
        Ok(Self { w: product(&u,&m), r,a,z })
    }
    // The claimed degree is not trusted. n is the numerator over 263.
    // The numerator action is zero iff the normalized action is zero,
    // since 263 is invertible modulo the pinned prime target order.
    fn accepts(&self,n:&[Q],claimed:&BigInt)->bool {
        pinned_degree(n,&self.w).as_ref() == Some(claimed)
            && action(n,&self.a,&self.z,&self.r) != BigInt::from(0)
            && divide_f_minus_one(n).is_none()
    }
}

#[test]
fn frozen_acceptance_rejects_model_substitution() {
    let verifier = FrozenAcceptance::load(MODEL,C).unwrap();
    let uv = quoted_row(U0,"best_good_coefficients_1_alpha_over_zeta",260).unwrap();
    let n = scaled(&paired(&uv));
    assert!(verifier.accepts(&n,&BigInt::from(1163)));
    assert!(!verifier.accepts(&n,&BigInt::from(58)));
    let mut one = vec![Q::int(0);130]; one[0] = Q::int(263);
    let mut fake = vec![Q::int(0);130]; fake[0] = Q::int(131*29);
    // Prior symbolic counterexample: the primitive is not a certificate API.
    assert_eq!(pinned_degree(&one,&fake),Some(BigInt::from(58)));
    assert_eq!(action(&one,&verifier.a,&verifier.z,&verifier.r),BigInt::from(263));
    assert!(!verifier.accepts(&one,&BigInt::from(58)));
    let altered = MODEL.replacen("437757780494337091951988197658988350132737717997465355587049346062029111324172260417750806326929091768161885455208692",
        "437757780494337091951988197658988350132737717997465355587049346062029111324172260417750806326929091768161885455208693",1);
    assert_ne!(altered,MODEL);
    assert!(FrozenAcceptance::load(&altered,C).is_err());
    let altered_controls = C.replacen("680564733841876926932320129493409985129",
        "680564733841876926932320129493409985131",1);
    assert_ne!(altered_controls,C);
    assert!(FrozenAcceptance::load(MODEL,&altered_controls).is_err());
    let mut corrupt = n.clone(); corrupt[1].0 += BigInt::from(1);
    assert!(!verifier.accepts(&corrupt,&BigInt::from(1163)));
    let zero = short_transfer_quadratic_kernel_controls::f_minus_one(&one);
    let degree = pinned_degree(&zero,&verifier.w).unwrap();
    assert!(!verifier.accepts(&zero,&degree));
}

// Composed fractional acceptance qualification, PR #301 (2026-12-02).
// Existing deterministic controls only; not a short-vector search.
// The two prior fractional tests checked arithmetic and action separately,
// while frozen_acceptance_rejects_model_substitution checked acceptance on
// integral witnesses. Exercise the combined boundary with fractional inputs.
// Run report: main c065aa43c82563808a9fd0e45ba69de53a042c05;
// prior test blob c5d3b197c562a6787d6b9df6ad91af744edfa7bb;
// #292 historical 15/15 receipt 97b6a45005bf47b7d72291a8039d14e5106bda85.
// New test is uncompiled/unexecuted at publication. Existing qualify.sh,
// Rust 1.90.0, cargo test --locked, 120s caps; no randomized treatment.
// Coordinator source review only, independent review pending.
#[test]
fn frozen_acceptance_composes_fractional_controls() {
    let verifier = FrozenAcceptance::load(MODEL,C).unwrap();
    let d = BigInt::from(263);
    let raw_generator = paired(&row_field(MODEL,"generator_numerator",260).unwrap());
    assert_eq!(raw_generator[0].0,BigInt::from(1));
    assert!(member(&raw_generator));

    // Direct residue comparison against the frozen generator, without the
    // recurrence in member(). Since its first coordinate is one, the first
    // numerator coordinate uniquely determines the coset modulo 263.
    let direct_member = |n: &[Q]| -> bool {
        n.len() == 130 && {
            let k = rem(&n[0].0,&d);
            n.iter().zip(&raw_generator).all(|(x,g)| {
                rem(&(&x.0-&k*&g.0),&d) == BigInt::from(0)
                    && rem(&(&x.1-&k*&g.1),&d) == BigInt::from(0)
            })
        }
    };
    let mut u = 1i64;
    let frac: Vec<_> = (0..130).map(|_| {
        let x = Q::pair(u,62*u%263); u=(1+18*u)%263; x
    }).collect();
    let zero = short_transfer_quadratic_kernel_controls::f_minus_one(&frac);
    let mut good = zero.clone();
    good[0].0 += &d;
    for n in [&zero,&good] {
        assert!(direct_member(n));
        assert!(member(n));
        assert_ne!(rem(&n[0].0,&d),BigInt::from(0));
    }
    let zero_degree = cartan_degree_control(&zero,&verifier.w);
    let good_degree = cartan_degree_control(&good,&verifier.w);
    assert_eq!(pinned_degree(&zero,&verifier.w),Some(zero_degree.clone()));
    assert_eq!(pinned_degree(&good,&verifier.w),Some(good_degree.clone()));
    assert_eq!(action(&zero,&verifier.a,&verifier.z,&verifier.r),BigInt::from(0));
    assert_eq!(action(&good,&verifier.a,&verifier.z,&verifier.r),d);
    assert!(!verifier.accepts(&zero,&zero_degree));
    assert!(verifier.accepts(&good,&good_degree));
    assert!(!verifier.accepts(&good,&(&good_degree+BigInt::from(1))));
    let mut corrupt = good.clone();
    corrupt[1].0 += BigInt::from(1);
    assert!(!direct_member(&corrupt));
    assert!(!member(&corrupt));
    assert!(!verifier.accepts(&corrupt,&good_degree));
}


// Separate bounded-certificate gate. This does not change the general
// acceptance contract or the immutable model/controls. No degree <=58
// witness is supplied. The cutoff is inclusive and applies to the
// polarization coefficient, not an independently constructed curve map.
fn degree58_cutoff(q: &BigInt) -> bool {
    q >= &BigInt::from(1) && q <= &BigInt::from(58)
}

impl FrozenAcceptance {
    fn accepts_degree58(&self, n: &[Q], claimed: &BigInt) -> bool {
        if !degree58_cutoff(claimed) || !self.accepts(n, claimed) {
            return false;
        }
        // The general predicate has already checked exact positive degree,
        // recurrence-based membership and nonzero action (and valuation).
        // Bind a second membership check directly to the frozen generator.
        let g = paired(&row_field(MODEL, "generator_numerator", 260).unwrap());
        let d = BigInt::from(263);
        assert_eq!(g[0].0, BigInt::from(1));
        let k = rem(&n[0].0, &d);
        let direct = n.len() == 130 && n.iter().zip(&g).all(|(x,v)| {
            rem(&(&x.0 - &k*&v.0), &d) == BigInt::from(0)
                && rem(&(&x.1 - &k*&v.1), &d) == BigInt::from(0)
        });
        // Distinct contraction order, same frozen model. If the independent
        // integral/positive-degree assertions fail, qualification fails;
        // this test harness is not an exception-safe public verifier API.
        direct && &cartan_degree_control(n, &self.w) == claimed
    }
}

#[test]
fn degree58_gate_rejects_archived_and_unqualified_inputs() {
    // Scalar-only boundary control: not a positive mathematical witness.
    for (q, expected) in [(-1,false),(0,false),(1,true),(57,true),
                         (58,true),(59,false),(1163,false)] {
        assert_eq!(degree58_cutoff(&BigInt::from(q)), expected);
    }
    let verifier = FrozenAcceptance::load(MODEL,C).unwrap();
    let n = paired(&quoted_row(F0,
        "best_good_numerator_over_263_1_alpha_over_zeta",260).unwrap());
    let old = BigInt::from(1163);
    assert!(verifier.accepts(&n,&old)); // existing accepted positive control
    assert!(!verifier.accepts_degree58(&n,&old)); // honest but above cutoff
    assert!(!verifier.accepts_degree58(&n,&BigInt::from(58))); // false claim
    let mut corrupt = n.clone();
    corrupt[1].0 += BigInt::from(1);
    assert!(!verifier.accepts_degree58(&corrupt,&BigInt::from(58)));
    assert!(!verifier.accepts_degree58(&[],&BigInt::from(58)));
    let zero = vec![Q::int(0);130];
    assert!(!verifier.accepts_degree58(&zero,&BigInt::from(0)));
    assert!(!verifier.accepts_degree58(&zero,&BigInt::from(58)));
}

// Fixed archive-span candidate (#367). The actual archive calculation is
// ignored by default: ordinary qualification must not launch it.
type SpanColumn = [BigInt; 2];
fn span_disc(a: &BigInt,b: &BigInt,c: &BigInt) -> BigInt {
    BigInt::from(4)*a*c-b*b
}
fn reduce_span(mut a: BigInt,mut b: BigInt,mut c: BigInt)
    -> (BigInt,BigInt,BigInt,SpanColumn,SpanColumn)
{
    let zero=BigInt::from(0);
    let one=BigInt::from(1);
    let disc=span_disc(&a,&b,&c);
    assert!(a>zero && c>zero && disc>zero);
    let mut e=[one.clone(),zero.clone()];
    let mut f=[zero.clone(),one.clone()];
    // Each exchange strictly decreases positive integral A. Fixed initial
    // A=1163 allows at most 1162 exchanges and one terminal shear.
    assert!(a<=BigInt::from(1163));
    for _ in 0..1163 {
        let den=BigInt::from(2)*&a;
        let residue=rem(&b,&den);
        let mut k=(&b-&residue)/&den;
        if residue>a { k+=&one; } // nearest integer, ties toward smaller
        c=&c-&k*&b+&k*&k*&a;
        b-=&den*&k;
        f=[&f[0]-&k*&e[0],&f[1]-&k*&e[1]];
        assert_eq!(span_disc(&a,&b,&c),disc);
        assert!(c>zero);
        if c<a {
            std::mem::swap(&mut a,&mut c);
            std::mem::swap(&mut e,&mut f);
        } else {
            assert!(-&a<=b && b<=a);
            let det=&e[0]*&f[1]-&e[1]*&f[0];
            assert!(det==one || det== -&one);
            return (a,b,c,e,f);
        }
    }
    panic!("proved preflight bound exceeded");
}
fn span_min_index(e: &BigInt,f: &BigInt) -> Option<usize> {
    if e != &BigInt::from(0) { Some(0) }
    else if f != &BigInt::from(0) { Some(1) }
    else { None }
}
#[test]
fn restricted_span_synthetic_controls() {
    let (a,b,c,e,f)=reduce_span(5.into(),12.into(),10.into());
    assert_eq!((a,b,c),(BigInt::from(3),BigInt::from(2),BigInt::from(5)));
    assert_eq!(e,[BigInt::from(-1),BigInt::from(1)]);
    assert_eq!(f,[BigInt::from(1),BigInt::from(0)]);
    let (a,b,c,e,f)=reduce_span(3.into(),(-3).into(),5.into());
    assert_eq!((a,b,c),(BigInt::from(3),BigInt::from(3),BigInt::from(5)));
    assert_eq!(e,[BigInt::from(1),BigInt::from(0)]);
    assert_eq!(f,[BigInt::from(1),BigInt::from(1)]);
    let z=BigInt::from(0);
    let o=BigInt::from(1);
    assert_eq!(span_min_index(&o,&o),Some(0));
    assert_eq!(span_min_index(&o,&z),Some(0));
    assert_eq!(span_min_index(&z,&o),Some(1));
    assert_eq!(span_min_index(&z,&z),None);
}
fn span_combine(u: &[Q],v: &[Q],col: &SpanColumn) -> Vec<Q> {
    assert_eq!(u.len(),130);
    assert_eq!(v.len(),130);
    let x=Q(col[0].clone(),BigInt::from(0));
    let y=Q(col[1].clone(),BigInt::from(0));
    u.iter().zip(v).map(|(s,t)| s.mul(&x).add(&t.mul(&y))).collect()
}
fn span_checked_degree(n: &[Q],verifier: &FrozenAcceptance,g: &[Q]) -> BigInt {
    let d=BigInt::from(263);
    assert!(member(n));
    assert_eq!(g.len(),130);
    assert_eq!(g[0].0,BigInt::from(1));
    let k=rem(&n[0].0,&d);
    assert!(n.iter().zip(g).all(|(x,y)|
        rem(&(&x.0-&k*&y.0),&d)==BigInt::from(0)
        && rem(&(&x.1-&k*&y.1),&d)==BigInt::from(0)));
    if n.iter().all(|x| x==&Q::int(0)) { return BigInt::from(0); }
    let q=cartan_degree_control(n,&verifier.w);
    assert_eq!(pinned_degree(n,&verifier.w),Some(q.clone()));
    q
}
#[test]
#[ignore = "explicit scientific execution admission and pinned qualification required"]
fn frozen_archived_span_minimum() {
    let verifier=FrozenAcceptance::load(MODEL,C).unwrap();
    let g=paired(&row_field(MODEL,"generator_numerator",260).unwrap());
    let uk="best_good_coefficients_1_alpha_over_zeta";
    let fk="best_good_numerator_over_263_1_alpha_over_zeta";
    let ur=quoted_row(U0,uk,260).unwrap();
    let vr=quoted_row(F0,fk,260).unwrap();
    assert_eq!(ur,quoted_row(U1,uk,260).unwrap());
    assert_eq!(vr,quoted_row(F1,fk,260).unwrap());
    let u=scaled(&paired(&ur));
    let v=paired(&vr);
    let a=span_checked_degree(&u,&verifier,&g);
    let c=span_checked_degree(&v,&verifier,&g);
    assert_eq!(a,BigInt::from(1163));
    assert_eq!(c,BigInt::from(1163));
    let eval=|n: &[Q]| action(n,&verifier.a,&verifier.z,&verifier.r);
    let au=eval(&u);
    let av=eval(&v);
    let d=BigInt::from(263);
    assert_eq!(au,rem(&(&d*scalar(U0,"best_good_target_residue").unwrap()),&verifier.r));
    assert_eq!(av,rem(&(&d*scalar(F0,"best_good_target_residue").unwrap()),&verifier.r));
    assert!(verifier.accepts(&u,&a) && verifier.accepts(&v,&c));
    let sum: Vec<Q>=u.iter().zip(&v).map(|(x,y)| x.add(y)).collect();
    let b=span_checked_degree(&sum,&verifier,&g)-&a-&c;
    let disc=span_disc(&a,&b,&c);
    println!("original form: A={a} B={b} C={c} discriminant={disc}");
    assert!(disc>=BigInt::from(0));
    if disc==BigInt::from(0) {
        assert!(u==v || sum.iter().all(|x| x==&Q::int(0)));
        assert!(au!=BigInt::from(0));
        assert!(!verifier.accepts_degree58(&u,&a));
        println!("rank=1 generated-span target-preserving minimum={a}");
        return;
    }
    let (a,b,c,e,f)=reduce_span(a,b,c);
    let en=span_combine(&u,&v,&e);
    let fn_=span_combine(&u,&v,&f);
    assert_eq!(span_checked_degree(&en,&verifier,&g),a);
    assert_eq!(span_checked_degree(&fn_,&verifier,&g),c);
    let sum: Vec<Q>=en.iter().zip(&fn_).map(|(x,y)| x.add(y)).collect();
    assert_eq!(span_checked_degree(&sum,&verifier,&g)-&a-&c,b);
    assert_eq!(span_disc(&a,&b,&c),disc);
    let ea=eval(&en);
    let fa=eval(&fn_);
    assert_eq!(ea,rem(&(&e[0]*&au+&e[1]*&av),&verifier.r));
    assert_eq!(fa,rem(&(&f[0]*&au+&f[1]*&av),&verifier.r));
    assert_eq!(ea==BigInt::from(0),divide_f_minus_one(&en).is_some());
    assert_eq!(fa==BigInt::from(0),divide_f_minus_one(&fn_).is_some());
    println!("reduced form: A={a} B={b} C={c}; columns={e:?},{f:?}; residues={ea},{fa}");
    let i=span_min_index(&ea,&fa).expect("nonzero action survives unimodular basis change");
    let (min,n)=if i==0 { (&a,&en) } else { (&c,&fn_) };
    assert!(verifier.accepts(n,min));
    println!("rank=2 generated-span target-preserving minimum={min}");
    let accepted=verifier.accepts_degree58(n,min);
    assert_eq!(accepted,degree58_cutoff(min));
    if accepted {
        println!("bounded numerator first row: {:?}",n.iter().map(|x| x.0.to_string()).collect::<Vec<_>>());
        println!("bounded numerator second row: {:?}",n.iter().map(|x| x.1.to_string()).collect::<Vec<_>>());
    }
}
