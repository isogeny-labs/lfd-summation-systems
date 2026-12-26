// LFD-ECC2K130-JACOBIAN: bounded text intake for one frozen branch.
// Build only after the accompanying input-pin checks. Not VIPR itself.
// No supplied root rows, no arbitrary target selection, no solver dispatch.
include!("2026-12-18-jacobian-exact-feasibility-kernel.rs");

const INTAKE_HEADER: &str = "jacobian-intake/v1 3 17 0a747e96888806b81562fbba94c8f6538e7f8750 8cc993ce2c351463618fc3d8b29c4f59a0851bdd";
const INTAKE_BYTES: usize = 4 * 1024 * 1024;
const INTAKE_LINE: usize = 41_000;
const COVERAGE: &str = include_str!("2026-12-18-jacobian-discriminant-coverage.txt");

#[derive(Debug, PartialEq, Eq)]
enum IntakeError { Malformed, Limit, WrongManifest, KernelUnresolved, InputUnresolved }
type IntakeResult<T> = Result<T, IntakeError>;

fn intake_nat(s: &str) -> IntakeResult<usize> {
    if s.is_empty() || !s.bytes().all(|b| b.is_ascii_digit())
        || (s.len() > 1 && s.starts_with('0')) {
        return Err(IntakeError::Malformed);
    }
    s.parse().map_err(|_| IntakeError::Limit)
}
fn intake_positive(s: &str) -> IntakeResult<Z> {
    if s.is_empty() || !s.bytes().all(|b| b.is_ascii_digit())
        || s.starts_with('0') { return Err(IntakeError::Malformed); }
    parse_z(s).ok_or(IntakeError::Limit)
}
fn intake_split(s: &str) -> IntakeResult<i64> {
    let digits = s.strip_prefix('-').unwrap_or(s);
    let value = intake_nat(digits)?;
    if s == "-0" { return Err(IntakeError::Malformed); }
    if value > 1_000_000 { return Err(IntakeError::Limit); }
    Ok(if s.starts_with('-') { -(value as i64) } else { value as i64 })
}
fn intake_line<'a>(lines: &mut std::str::SplitTerminator<'a, char>) -> IntakeResult<&'a str> {
    let line = lines.next().ok_or(IntakeError::Malformed)?;
    if line.len() > INTAKE_LINE { return Err(IntakeError::Limit); }
    if line.is_empty() || line.starts_with(' ') || line.ends_with(' ')
        || line.contains("  ") || !line.bytes().all(|b| b == b' ' || b.is_ascii_graphic()) {
        return Err(IntakeError::Malformed);
    }
    Ok(line)
}
fn intake_tick(budget: &mut usize) -> IntakeResult<()> {
    if tick(budget) { Ok(()) } else { Err(IntakeError::Limit) }
}
fn intake_block(lines: &mut std::str::SplitTerminator<'_, char>, depth: usize,
                budget: &mut usize) -> IntakeResult<Block> {
    if depth > DEPTH { return Err(IntakeError::Limit); }
    intake_tick(budget)?;
    if intake_line(lines)? != "block" { return Err(IntakeError::Malformed); }
    let mut steps = Vec::new();
    loop {
        let line = intake_line(lines)?;
        let mut t = line.split(' ');
        match t.next() {
            Some("combine") => {
                intake_tick(budget)?;
                let mut v = Vec::new();
                while let Some(i) = t.next() {
                    if v.len() == FANIN { return Err(IntakeError::Limit); }
                    let w = t.next().ok_or(IntakeError::Malformed)?;
                    v.push((intake_nat(i)?, intake_positive(w)?));
                }
                if v.is_empty() { return Err(IntakeError::Malformed); }
                steps.push(Derive::Combine(v));
            }
            Some("divide") => {
                intake_tick(budget)?;
                let i = intake_nat(t.next().ok_or(IntakeError::Malformed)?)?;
                let q = intake_positive(t.next().ok_or(IntakeError::Malformed)?)?;
                if t.next().is_some() { return Err(IntakeError::Malformed); }
                steps.push(Derive::DivideCeil(i, q));
            }
            Some("contradiction") => {
                let i = intake_nat(t.next().ok_or(IntakeError::Malformed)?)?;
                if t.next().is_some() { return Err(IntakeError::Malformed); }
                return Ok(Block { steps, end: End::Contradiction(i) });
            }
            Some("split") => {
                let var = intake_nat(t.next().ok_or(IntakeError::Malformed)?)?;
                let m = intake_split(t.next().ok_or(IntakeError::Malformed)?)?;
                if t.next().is_some() { return Err(IntakeError::Malformed); }
                let low = Box::new(intake_block(lines, depth + 1, budget)?);
                let high = Box::new(intake_block(lines, depth + 1, budget)?);
                return Ok(Block { steps, end: End::Split { var, m, low, high } });
            }
            _ => return Err(IntakeError::Malformed),
        }
    }
}
fn intake_parse(bytes: &[u8], header: &str) -> IntakeResult<Block> {
    if bytes.len() > INTAKE_BYTES { return Err(IntakeError::Limit); }
    let s = std::str::from_utf8(bytes).map_err(|_| IntakeError::Malformed)?;
    if !s.ends_with('\n') { return Err(IntakeError::Malformed); }
    let mut lines = s.split_terminator('\n');
    if intake_line(&mut lines)? != header { return Err(IntakeError::WrongManifest); }
    let mut budget = STEPS;
    let proof = intake_block(&mut lines, 0, &mut budget)?;
    if lines.next().is_some() { return Err(IntakeError::Malformed); }
    Ok(proof)
}
fn intake_target(bytes: &[u8]) -> IntakeResult<()> {
    let proof = intake_parse(bytes, INTAKE_HEADER)?;
    if COVERAGE.lines().filter(|l| *l == "3 17 1 1 1").count() != 1 {
        return Err(IntakeError::InputUnresolved);
    }
    let t = archived_table();
    let root = roots(3, 17, &t);
    if root.n != 149 || root.rows.len() != 59_941 {
        return Err(IntakeError::InputUnresolved);
    }
    if check(&root.rows, root.n, &proof) { Ok(()) } else { Err(IntakeError::KernelUnresolved) }
}
#[cfg(not(test))]
fn main() {
    use std::io::Read;
    let mut bytes = Vec::new();
    if std::io::stdin().lock().take((INTAKE_BYTES + 1) as u64).read_to_end(&mut bytes).is_err() {
        eprintln!("UNRESOLVED input read"); std::process::exit(2);
    }
    match intake_target(&bytes) {
        Ok(()) => println!("CERTIFICATE_ACCEPTED d=3 k=17 (conditional root assumptions)"),
        Err(e) => { eprintln!("UNRESOLVED {:?}", e); std::process::exit(2); }
    }
}
#[test]
fn intake_rounding_and_syntax_controls() {
    let r = [Row::unit(0, 2, 1), Row::unit(0, -2, -1)];
    let good = b"toy\nblock\ndivide 0 2\ndivide 1 2\ncombine 2 1 3 1\ncontradiction 4\n";
    assert!(check(&r, 1, &intake_parse(good, "toy").unwrap()));
    assert_eq!(intake_parse(good, INTAKE_HEADER).err(), Some(IntakeError::WrongManifest));
    for bad in [
        "toy\nblock\ncombine 0 0\ncontradiction 2\n",
        "toy\nblock\ndivide 0 +2\ncontradiction 2\n",
        "toy\nblock\ncontradiction 0\n\n",
        "toy\nblock\ncontradiction 00\n",
        "toy\nblock\ncontradiction 0",
        "toy\nblock\nsplit 0 0\nblock\ncontradiction 0\n",
    ] {
        assert_eq!(intake_parse(bad.as_bytes(), "toy").err(), Some(IntakeError::Malformed));
    }
    let too_big = vec![b'x'; INTAKE_BYTES + 1];
    assert_eq!(intake_parse(&too_big, "toy").err(), Some(IntakeError::Limit));
    let huge = format!("toy\nblock\ncombine 0 {}\ncontradiction 2\n", "9".repeat(1235));
    assert_eq!(intake_parse(huge.as_bytes(), "toy").err(), Some(IntakeError::Limit));
}
#[test]
fn intake_scope_and_target_controls() {
    let r = [Row::unit(0, 1, 1), Row::unit(0, -1, 0)];
    let good = b"toy\nblock\nsplit 0 0\nblock\ncombine 0 1 2 1\ncontradiction 3\nblock\ncombine 1 1 2 1\ncontradiction 3\n";
    assert!(check(&r, 1, &intake_parse(good, "toy").unwrap()));
    let sibling = b"toy\nblock\nsplit 0 0\nblock\ncombine 0 1 2 1\ncontradiction 3\nblock\ncontradiction 3\n";
    assert!(!check(&r, 1, &intake_parse(sibling, "toy").unwrap()));
    let fake = format!("{}\nblock\ncontradiction 0\n", INTAKE_HEADER);
    assert_eq!(intake_target(fake.as_bytes()), Err(IntakeError::KernelUnresolved));
    let wrong = fake.replacen("3 17", "3 19", 1);
    assert_eq!(intake_target(wrong.as_bytes()), Err(IntakeError::WrongManifest));
    let deep = format!("toy\n{}", "block\nsplit 0 0\n".repeat(DEPTH+1));
    assert_eq!(intake_parse(deep.as_bytes(), "toy").err(), Some(IntakeError::Limit));
}
