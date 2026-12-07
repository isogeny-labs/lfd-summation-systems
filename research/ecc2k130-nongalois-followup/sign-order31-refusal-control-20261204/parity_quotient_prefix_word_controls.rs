// Append-only test fragment for quotient source blob 3c4d23fcf3e3d7892806e33fc9a605723615c216.
// Preparation only. Do not execute until prior replays are qualified and this exact
// concatenation has independent review and separate bounded execution admission.
#[test]
fn fixed_rectangle_prefix_word() {
    const WORD: [usize; 15] = [
        POWER, POWER, POWER,
        ROW, DOT, DOT, ROW, DOT, DOT, ROW, DOT, DOT,
        GCD, WIDTH, WIDTH,
    ];
    const FULL: [u32; 5] = [3, 6, 1, 2, 3];
    let support = [[0, 0], [0, 1], [7, 0]];
    let mut total = [0u32; 5];
    let mut calls = 0u32;
    let mut check = |cap: [u32; 5], outcome: Result<Outcome, Stop>, expected: [u32; 5]| {
        let mut meter = Meter::new(cap);
        assert_eq!(certificate(&support, [1, 0], 7, 3, &mut meter), outcome,
            "cap {:?}", cap);
        assert_eq!(meter.used, expected, "cap {:?}", cap);
        assert!(meter.used.iter().zip(cap).all(|(a,b)| *a <= b));
        for j in 0..5 {
            total[j] += meter.used[j];
        }
        calls += 1;
    };
    let mut prefix = [0u32; 5];
    // Exactly one refusal before each event of the successful fixed path.
    // Other lanes retain their full caps; expected prefix is from the literal word.
    for &event in &WORD {
        let mut cap = FULL;
        cap[event] = prefix[event];
        check(cap, Err(Stop::Budget(event)), prefix);
        prefix[event] += 1;
    }
    assert_eq!(prefix, FULL);
    check(FULL, Ok(Outcome::Excluded(4)), FULL);
    // Two simultaneously short lanes; temporal order, not lane-number order.
    check([0, 6, 1, 2, 2], Err(Stop::Budget(POWER)), [0, 0, 0, 0, 2]);
    check([2, 0, 1, 2, 3], Err(Stop::Budget(DOT)), [1, 0, 0, 0, 3]);
    assert_eq!(calls, 18);
    assert_eq!(total, [28, 45, 3, 3, 47]);
}
