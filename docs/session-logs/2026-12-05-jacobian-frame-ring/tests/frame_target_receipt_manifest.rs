//! Binding-only qualification of the exact #471 candidate receipt/manifest bytes.
//! This does not grant target admission or verify determinant arithmetic anew.
use std::io::Write;
use std::process::{Command, Stdio};
const H: &[u8] = include_bytes!("../../2026-12-05-jacobian-hermitian-determinant-receipt.md");
const B: &[u8] = include_bytes!("../../2026-12-05-jacobian-lift-determinants.md");
const REPORT: &str = include_str!("../../2026-12-06-jacobian-target-receipt-provenance.md");
const HP: &str = "ba5b2009ca5c2228a58ce3d376eaa5556b6a3d053fc0f74ac867fb7cda93210c";
const BP: &str = "bfc1d15f63c1754a2169b4f36046c9101ae47884759300fdd14f44fb03ab111f";
const RP: &str = "8dc0bd9f4b802b4dd52560dcb24fa3f754fdd9a5206d4aa2a0b263f692e941dd";
const DP: &str = "5b43dd33cb3221189f00dd3db97f14b5a3076a9677756b451f47b7b2e36b29c2";
const PP: &str = "90d642500c921f557e32de059c43387747befc82fe0b933b02eebf8f5f1eec79";
const CAP: usize = 4 * 1024 * 1024;
fn hash(bytes: &[u8]) -> String {
    let mut child = Command::new("sha256sum").arg("-").stdin(Stdio::piped())
        .stdout(Stdio::piped()).spawn().expect("trusted sha256sum");
    let written = child.stdin.take().unwrap().write_all(bytes);
    let out = child.wait_with_output().expect("hash output");
    written.expect("hash input");
    assert!(out.status.success());
    let text = String::from_utf8(out.stdout).unwrap();
    let digest = text.strip_suffix("  -\n").unwrap();
    assert_eq!(digest.len(), 64);
    assert!(digest.bytes().all(|b| b.is_ascii_digit() || (b'a'..=b'f').contains(&b)));
    digest.to_owned()
}
fn bundle(h: &[u8], b: &[u8]) -> Vec<u8> {
    let mut out = b"JFDREC01\n".to_vec();
    for part in [h,b] {
        out.extend_from_slice(format!("{}\n", part.len()).as_bytes());
        out.extend_from_slice(part);
    }
    out
}
fn take_part<'a>(rest: &mut &'a [u8]) -> Option<&'a [u8]> {
    let end = rest.iter().position(|&v| v == b'\n')?;
    // 4 MiB cap implies at most seven decimal length digits.
    if end == 0 || end > 7 { return None; }
    let s = std::str::from_utf8(&rest[..end]).ok()?;
    if !s.bytes().all(|v|v.is_ascii_digit()) {return None;}
    let len: usize = s.parse().ok()?;
    if len.to_string() != s || len > CAP { return None; }
    let tail = &rest[end+1..];
    if tail.len() < len { return None; }
    let (part, after) = tail.split_at(len);
    *rest = after;
    Some(part)
}
fn split_bundle(bytes: &[u8]) -> Option<(&[u8], &[u8])> {
    if bytes.len() > CAP { return None; }
    let mut rest = bytes.strip_prefix(b"JFDREC01\n")?;
    let h = take_part(&mut rest)?;
    let b = take_part(&mut rest)?;
    if !rest.is_empty() { return None; }
    Some((h,b))
}
fn manifest(arm: &str) -> &str {
    let heading = format!("### {arm} candidate manifest\n");
    let after = REPORT.split_once(&heading).unwrap().1;
    // The archived text fence is exact bytes, including the final LF.
    after.split_once("\x60\x60\x60text\n").unwrap().1.split_once("\x60\x60\x60").unwrap().0
}
fn binding_ok(m: &str, h: &[u8], b: &[u8], expected_arm: &str) -> bool {
    let pin = match expected_arm { "direct"=>DP, "plu"=>PP, _=>return false };
    if m.len()>CAP || h.len()>CAP || b.len()>CAP {return false;}
    let encoded=bundle(h,b);
    if encoded.len()>CAP { return false; }
    // Trust pins are external constants, never taken from caller metadata.
    hash(h)==HP && hash(b)==BP && hash(&encoded)==RP && hash(m.as_bytes())==pin
}
#[test]
fn immutable_receipt_bundle() {
    assert_eq!(hash(b"abc"),"ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad");
    assert_eq!((H.len(),B.len()),(104115,11401));
    assert_eq!(hash(H),HP); assert_eq!(hash(B),BP);
    let encoded=bundle(H,B);
    assert_eq!(encoded.len(),115538); assert_eq!(hash(&encoded),RP);
    assert_eq!(split_bundle(&encoded),Some((H,B)));
    println!("receipt bundle bytes={} sha256={}",encoded.len(),RP);
}
#[test]
fn strict_length_and_eof_controls() {
    for bad in [
        &b"JFDREC01\n01\nx1\ny"[..],
        &b"JFDREC01\n+1\nx1\ny"[..],
        &b"JFDREC01\n1\nx2\ny"[..],
        &b"JFDREC01\n1\nx1\ny\n"[..],
        &b"JFDREC01\n99999999\n"[..],
        &b"JFDREC00\n1\nx1\ny"[..],
    ] { assert!(split_bundle(bad).is_none()); }
    assert_eq!(split_bundle(b"JFDREC01\n1\nx1\ny"),Some((&b"x"[..],&b"y"[..])));
    let encoded=bundle(H,B);
    assert!(split_bundle(&encoded[..encoded.len()-1]).is_none());
    let reversed=bundle(B,H);
    assert_eq!(split_bundle(&reversed),Some((B,H)));
    assert_ne!(hash(&reversed),RP);
}
#[test]
fn candidate_manifests_and_cross_arm() {
    let d=manifest("direct"); let p=manifest("plu");
    assert_eq!((d.len(),p.len()),(1840,1430));
    for (m,arm,pin) in [(d,"direct",DP),(p,"plu",PP)] {
        assert!(m.is_ascii() && m.ends_with('\n') && !m.contains('\r'));
        assert_eq!(hash(m.as_bytes()),pin);
        let mut fields=std::collections::BTreeMap::new();
        for line in m.lines() {
            let (k,v)=line.split_once('=').unwrap();
            assert!(!k.is_empty() && !v.is_empty());
            assert!(fields.insert(k,v).is_none());
        }
        assert_eq!(fields.get("arm"),Some(&arm));
        assert_eq!(fields.get("h_receipt_sha256"),Some(&HP));
        assert_eq!(fields.get("b_receipt_sha256"),Some(&BP));
        assert_eq!(fields.get("receipt_bundle_sha256"),Some(&RP));
        assert_eq!(fields.get("target_authorization"),Some(&"NOT_GRANTED_BY_THIS_MANIFEST"));
        assert!(binding_ok(m,H,B,arm));
        println!("arm={arm} manifest bytes={} sha256={pin}",m.len());
    }
    assert!(!binding_ok(d,H,B,"plu")); assert!(!binding_ok(p,H,B,"direct"));
}
#[test]
fn receipt_and_manifest_mutations() {
    let d=manifest("direct");
    let mut h=H.to_vec(); h[0]^=1;
    let mut b=B.to_vec(); b[0]^=1;
    assert!(!binding_ok(d,&h,B,"direct")); assert!(!binding_ok(d,H,&b,"direct"));
    assert!(!binding_ok(d,B,H,"direct"));
    // A self-consistent untrusted updated manifest still fails external pins.
    let new_bundle=hash(&bundle(&h,B));
    let changed=d.replace(HP,&hash(&h)).replace(RP,&new_bundle);
    assert!(!binding_ok(&changed,&h,B,"direct"));
    assert!(!binding_ok(&format!("{d}\n"),H,B,"direct"));
    assert!(!binding_ok(&d.replace("arm=direct","arm=plu"),H,B,"direct"));
}
