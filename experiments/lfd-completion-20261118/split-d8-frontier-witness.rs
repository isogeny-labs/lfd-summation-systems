//! Conditional, streaming one-step D8 witness identity checker.
//! This is NOT a D7 replay verifier or an exact D8 closure verifier.
//! Requires external verification of the original input/basis/ledger hashes
//! and complete D7 replay with closedness. See split-d8-seeded-lift-20261130.md.
//! stdin: decoded D7 basis; argv: original D7 input, original D8 input, witness.
//! Witness format: count, then sorted triples (row_id, op, coefficient).
//! op=0..17 shifts a degree-7 row by that variable; op=18 is unshifted.
//! This candidate is intentionally not wired into production or CI before
//! local compile/test, independent review, and the existing admission gates.

use std::collections::{HashMap, HashSet};
use std::fs;
use std::io::{self, BufRead, Read};

const ROWS: usize = 27_838;
const LOW_ROWS: usize = 5_895;
const MAX_ENTRIES: usize = 422_812;
const MAX_TERMS: usize = 4_000_000;
const MAX_LINE: usize = 4 * 1024 * 1024;
const MASK: u64 = (1 << 15) - 1;
const CODE_LIMIT: u64 = 1 << 33;

fn degree(code: u64) -> u32 {
    assert!(code < CODE_LIMIT, "out-of-range code");
    (code & MASK).count_ones()
        + (0..3).map(|j| ((code >> (15 + 6*j)) & 63) as u32).sum::<u32>()
}

fn shifted(code: u64, op: usize) -> u64 {
    assert!(op <= 18);
    let dst = if op == 18 {
        code
    } else if op < 15 {
        let offset = 3 * (op / 3);
        let block = ((code >> offset) & 7) + (1 << (op % 3));
        (code & !(7u64 << offset)) | ((block & 7) << offset)
    } else {
        let offset = 15 + 6*(op-15);
        assert!(((code >> offset) & 63) < 63, "auxiliary overflow");
        code + (1u64 << offset)
    };
    assert!(degree(dst) <= 8, "overdegree product");
    dst
}

fn bounded_text(path: &str, cap: u64) -> String {
    let mut out = String::new();
    fs::File::open(path).unwrap().take(cap+1).read_to_string(&mut out).unwrap();
    assert!((out.len() as u64) <= cap, "file size cap");
    out
}

fn numbers(s: &str) -> Vec<u64> {
    s.split_whitespace().map(|x| x.parse().expect("unsigned integer")).collect()
}

fn validate_inputs(d7: &str, d8: &str) -> u64 {
    let a = numbers(d7);
    let b = numbers(d8);
    assert!(a.len() >= 9 && b.len() >= 9);
    let p = a[0];
    assert!(p == 114_689 || p == 163_841);
    assert_eq!(&a[..5], &[p, 5, 3, 3, 7]);
    assert_eq!(&b[..5], &[p, 5, 3, 3, 8]);
    assert_eq!(&a[8..], &b[8..], "different generators");
    // These are the original four normalized split generators, with their
    // exact bytes to be bound by the outer receipt verifier.
    assert_eq!(a[8], 4);
    let mut i = 9;
    for expected in [13usize, 13, 13, 9] {
        assert_eq!(a[i] as usize, expected);
        i += 1;
        let mut seen = HashSet::new();
        for _ in 0..expected {
            let code = a[i];
            let c = a[i+1];
            assert!(degree(code) <= 7 && c > 0 && c < p && seen.insert(code));
            i += 2;
        }
    }
    assert_eq!(i, a.len());
    p
}

type Witness = Vec<Vec<(usize, u64)>>;

fn parse_witness(text: &str, p: u64, rows: usize, cap: usize) -> Witness {
    let mut it = text.split_whitespace().map(|x| x.parse::<u64>().expect("integer"));
    let count = it.next().expect("missing count");
    assert!(count > 0 && count <= cap as u64);
    let mut by_row = vec![Vec::new(); rows];
    let mut prior = None;
    for _ in 0..count {
        let row = it.next().expect("missing row");
        let op = it.next().expect("missing operation");
        let c = it.next().expect("missing coefficient");
        assert!(row < rows as u64 && op <= 18 && c > 0 && c < p);
        let key = (row, op);
        if let Some(old) = prior {
            assert!(old < key, "duplicate or unsorted witness key");
        }
        prior = Some(key);
        by_row[row as usize].push((op as usize,c));
    }
    assert!(it.next().is_none(), "extra witness data");
    by_row
}

fn read_line_bounded<R: BufRead>(reader: &mut R) -> Option<String> {
    let mut line = String::new();
    let n = (&mut *reader).take((MAX_LINE+1) as u64).read_line(&mut line).unwrap();
    if n == 0 { return None; }
    assert!(n <= MAX_LINE && line.ends_with('\n'), "oversize or incomplete row");
    Some(line)
}

fn check_identity<R: BufRead>(
    reader: &mut R, witness: &Witness, p: u64,
    expected_rows: usize, expected_low: usize, term_cap: usize,
) -> (usize, usize) {
    assert_eq!(witness.len(), expected_rows);
    let mut sum: HashMap<u64, u64> = HashMap::new();
    let mut pivots = HashSet::new();
    let mut low = 0;
    let mut total_terms = 0usize;
    for id in 0..expected_rows {
        let line = read_line_bounded(reader).expect("missing seed row");
        let v = numbers(&line);
        assert!(v.len() >= 4 && v[0] == id as u64);
        let nt = v[1];
        assert!(nt > 0 && nt <= 106_970);
        assert_eq!(v.len(), 2+2*nt as usize);
        total_terms = total_terms.checked_add(nt as usize).expect("term overflow");
        assert!(total_terms <= term_cap, "seed term cap");
        let lead = v[2];
        let d = degree(lead);
        assert!(d <= 7 && v[3] == 1 && pivots.insert(lead), "invalid pivot");
        if d < 7 { low += 1; }
        for &(op, c) in &witness[id] {
            assert!(op <= 18 && c > 0 && c < p);
            assert!(op == 18 || d == 7, "only frontier rows may be shifted");
        }
        let mut prev = None;
        for pair in v[2..].chunks_exact(2) {
            let code = pair[0];
            let value = pair[1];
            let key = (degree(code), code);
            assert!(key.0 <= 7 && value > 0 && value < p);
            if let Some(old) = prev { assert!(old > key, "unsorted or duplicate term"); }
            prev = Some(key);
            for &(op, c) in &witness[id] {
                let dst = shifted(code, op);
                let next = (sum.get(&dst).copied().unwrap_or(0) + c*value) % p;
                if next == 0 { sum.remove(&dst); }
                else { sum.insert(dst,next); }
            }
        }
    }
    assert!(read_line_bounded(reader).is_none(), "extra seed rows");
    assert_eq!(low, expected_low, "seed low-row profile mismatch");
    assert_eq!(sum.len(),1,"nonconstant or zero identity");
    assert_eq!(sum.get(&0),Some(&1),"not the unit identity");
    (low,total_terms)
}

fn main() {
    let args: Vec<_> = std::env::args().collect();
    assert_eq!(args.len(),4,"usage: checker original-D7.txt original-D8.txt witness.txt < verified-decoded-D7-basis");
    let a = bounded_text(&args[1],64*1024);
    let b = bounded_text(&args[2],64*1024);
    let p = validate_inputs(&a,&b);
    let w = parse_witness(&bounded_text(&args[3],16*1024*1024),p,ROWS,MAX_ENTRIES);
    let (low,terms) = check_identity(&mut io::stdin().lock(),&w,p,ROWS,LOW_ROWS,MAX_TERMS);
    println!("{{\"status\":\"identity_passed\",\"prime\":{},\"seed_rows\":{},\"low_rows\":{},\"seed_terms\":{},\"seed_membership_checked\":false,\"closed_check\":false}}",p,ROWS,low,terms);
}

#[cfg(test)]
mod tests {
    use super::*;
    use std::io::Cursor;
    #[test]
    fn carry_wrap_and_auxiliary() {
        assert_eq!(shifted(4,2),0);
        assert_eq!(shifted(1,0),2);
        assert_eq!(shifted(1<<15,15),2<<15);
        assert_eq!(shifted(1<<21,16),2<<21);
        assert_eq!(shifted(1<<27,17),2<<27);
        assert_eq!(shifted(7,18),7);
    }
    #[test]
    fn unshifted_identity_arithmetic_only() {
        let w = parse_witness("1\n0 18 1\n",114689,1,19);
        assert_eq!(check_identity(&mut Cursor::new(b"0 1 0 1\n"),&w,114689,1,1,1),(1,1));
    }
    #[test]
    #[should_panic(expected="not the unit identity")]
    fn incorrect_unit_coefficient() {
        let w = parse_witness("1\n0 18 2\n",114689,1,19);
        check_identity(&mut Cursor::new(b"0 1 0 1\n"),&w,114689,1,1,1);
    }
    #[test]
    #[should_panic(expected="only frontier rows may be shifted")]
    fn refuse_unnecessary_low_shift() {
        let w = parse_witness("1\n0 0 1\n",114689,1,19);
        check_identity(&mut Cursor::new(b"0 1 0 1\n"),&w,114689,1,1,1);
    }
    #[test]
    #[should_panic(expected="duplicate or unsorted witness key")]
    fn refuse_duplicate() {
        parse_witness("2\n0 18 1\n0 18 1\n",114689,1,19);
    }
    #[test]
    #[should_panic(expected="oversize or incomplete row")]
    fn refuse_truncated() {
        let w = parse_witness("1\n0 18 1\n",114689,1,19);
        check_identity(&mut Cursor::new(b"0 1 0 1"),&w,114689,1,1,1);
    }
}
