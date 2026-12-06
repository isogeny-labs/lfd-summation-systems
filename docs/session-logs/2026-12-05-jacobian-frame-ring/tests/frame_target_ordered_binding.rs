//! Binding-only archive replay. Does not call target frame arithmetic or alter
//! the frozen producer/auth adapter. Candidate test, pending pinned Rust run.
use std::io::Write;
use std::process::{Command, Stdio};
const N: usize = 130;
const CRT: &str = include_str!("../../2026-12-04-jacobian-target-crt-matrices.txt");
const PLU: &str = include_str!("../../2026-12-04-jacobian-target-plu-factors.txt");
const DIRECT: &str = "248ff212ab681eb8bf52da4241e5ed378bc95048a174edc26133ff2781910e82";
const LIFT: &str = "d636e5ec0825cdfed3b6257495639f931079cf324c6813362a88f6ad8ec479c9";
type Pair = (i32, i32);
fn hash(s: &str) -> String {
    let mut child = Command::new("sha256sum").arg("-").stdin(Stdio::piped())
        .stdout(Stdio::piped()).spawn().expect("trusted sha256sum");
    let write_result = child.stdin.take().unwrap().write_all(s.as_bytes());
    let out = child.wait_with_output().expect("hash output");
    write_result.expect("hash input");
    assert!(out.status.success());
    let text = String::from_utf8(out.stdout).unwrap();
    let digest = text.strip_suffix("  -\n").unwrap();
    assert_eq!(digest.len(), 64);
    assert!(digest.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b)));
    digest.to_owned()
}
fn canon(m: &[Vec<Pair>]) -> String {
    assert_eq!(m.len(), N);
    let mut out = String::new();
    for row in m {
        assert_eq!(row.len(), N);
        for (j, &(a, b)) in row.iter().enumerate() {
            assert!(i64::from(a).abs() + 2*i64::from(b).abs() <= 476);
            if j != 0 { out.push(' '); }
            out.push_str(&format!("{a},{b}"));
        }
        out.push('\n');
    }
    out
}
fn parse(s: &str) -> Pair {
    let (a,b)=s.split_once(',').unwrap();
    let x=a.parse::<i32>().unwrap(); let y=b.parse::<i32>().unwrap();
    assert_eq!(x.to_string(),a); assert_eq!(y.to_string(),b);
    (x,y)
}
#[test]
fn actual_archive_ordered_b_pins() {
    assert_eq!(hash("abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
    assert_eq!(hash(CRT),"87eff42c9aa6bc29a4f36cc7a2286c96e1cdd805c7654eff33c4a874f2537d15");
    assert_eq!(hash(PLU),"c8a9cf17b4c9173ca9fa64f8fd91b1bc8b97ae17c160149f7b13d24f246a637c");
    let c:Vec<_>=CRT.lines().collect(); let p:Vec<_>=PLU.lines().collect();
    assert_eq!(c.len(),394); assert_eq!(p.len(),399);
    assert_eq!(c[262],"C=H(alpha=1)^-1"); assert_eq!(p[266],"U pairs (a,b)");
    let inv=&c[263..393];
    assert!(inv.iter().all(|row|row.len()==N && row.bytes().all(|x|x==b'0'||x==b'1')));
    let d:Vec<Vec<Pair>>=inv.iter().enumerate().map(|(i,row)|row.bytes().enumerate().map(|(j,v)|{
        let diag=if i==j {1} else {0};
        (-diag,i32::from(v-b'0')-diag)
    }).collect()).collect();
    let u:Vec<Vec<Pair>>=p[267..397].iter().map(|row|row.split_ascii_whitespace().map(parse).collect()).collect();
    let ds=canon(&d); let us=canon(&u);
    assert_eq!(ds.len(),67786); assert_eq!(us.len(),111285);
    assert_eq!(us,p[267..397].join("\n")+"\n");
    for m in [&d,&u] { for (i,row) in m.iter().enumerate() { for (j,&(a,b)) in row.iter().enumerate() {
        assert_eq!(a.rem_euclid(2),if i==j {1} else {0});
        assert_eq!((a+b).rem_euclid(2),i32::from(inv[i].as_bytes()[j]-b'0'));
    }}}
    assert_eq!(hash(&ds),DIRECT); assert_eq!(hash(&us),LIFT); assert_ne!(DIRECT,LIFT);
    // Matched substitution: identical mod-2 data do not authenticate the other arm.
    assert_ne!(hash(&us),DIRECT); assert_ne!(hash(&ds),LIFT);
}
