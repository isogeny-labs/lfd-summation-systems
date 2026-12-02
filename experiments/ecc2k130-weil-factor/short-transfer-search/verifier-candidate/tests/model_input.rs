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
