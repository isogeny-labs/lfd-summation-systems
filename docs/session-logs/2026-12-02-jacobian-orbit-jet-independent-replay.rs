//! Exact standalone replay of the frozen dimension-two Jacobian control.
//!
//! Build with Rust 1.85.1 or later, edition 2021, without external crates.
//! The original Python replay remains an independent arithmetic comparison.
//! Global section identification, geometric descent, and genus 130 are not
//! certified by this finite computation.

use std::collections::BTreeSet;

const RECEIPT: &str = include_str!("2026-12-02-jacobian-f8-execution-receipt.md");
const F64_MODULUS: u8 = 0b1000011; // X^6 + X + 1
type Point = Option<(u8, u8)>;
type Pair = (Point, Point);
type Column = [u8; 45];
type Triple = [u8; 3];
type Series = [u8; 3];

const FORWARD_MATRIX: &str = "matrix=[[6, 3, 7, 7, 7], [3, 5, 3, 3, 3], [0, 0, 6, 0, 3], [0, 0, 4, 1, 7], [0, 0, 3, 0, 5]] determinant=1 fixed_count=32 ambient_rank=5";
const INVERSE_MATRIX: &str = "matrix=[[5, 3, 4, 4, 4], [3, 6, 3, 3, 3], [0, 0, 5, 0, 3], [0, 0, 7, 1, 4], [0, 0, 3, 0, 6]] determinant=1 fixed_count=32 ambient_rank=5";
const PINNED_A: Column = [
    6, 6, 6, 5, 0, 5, 3, 6, 0, 3, 3, 5, 5, 3, 5, 3, 3, 5, 5, 6, 0, 5, 0, 0, 0, 0, 0, 0, 0, 0, 5, 0,
    3, 3, 5, 5, 3, 0, 0, 0, 0, 0, 0, 0, 0,
];
const PINNED_B: Column = [
    5, 5, 5, 3, 0, 3, 6, 5, 0, 6, 6, 3, 3, 6, 3, 6, 6, 3, 3, 5, 0, 3, 0, 0, 0, 0, 0, 0, 0, 0, 3, 0,
    6, 6, 3, 3, 6, 0, 0, 0, 0, 0, 0, 0, 0,
];

fn mulf(mut a: u8, mut b: u8) -> u8 {
    assert!(a < 64 && b < 64);
    let mut out = 0;
    while b != 0 {
        if b & 1 != 0 {
            out ^= a;
        }
        b >>= 1;
        a <<= 1;
        if a & 64 != 0 {
            a ^= F64_MODULUS;
        }
    }
    out
}

// Independent carryless product followed by descending polynomial reduction.
fn mulf_reference(a: u8, b: u8) -> u8 {
    let mut product: u16 = 0;
    for bit in 0..6 {
        if b & (1 << bit) != 0 {
            product ^= u16::from(a) << bit;
        }
    }
    for degree in (6..=10).rev() {
        if product & (1 << degree) != 0 {
            product ^= u16::from(F64_MODULUS) << (degree - 6);
        }
    }
    assert!(product < 64);
    product as u8
}

fn powf(mut a: u8, mut n: u32) -> u8 {
    let mut out = 1;
    while n != 0 {
        if n & 1 != 0 {
            out = mulf(out, a);
        }
        a = mulf(a, a);
        n >>= 1;
    }
    out
}

fn invf(a: u8) -> u8 {
    assert_ne!(a, 0, "division by zero");
    powf(a, 62)
}

fn divf(a: u8, b: u8) -> u8 {
    mulf(a, invf(b))
}

fn frob(p: Point, power: usize) -> Point {
    p.map(|(mut x, mut y)| {
        for _ in 0..power {
            x = mulf(x, x);
            y = mulf(y, y);
        }
        (x, y)
    })
}

fn neg(p: Point) -> Point {
    p.map(|(x, y)| (x, x ^ y))
}

fn addp(p: Point, q: Point) -> Point {
    let (x1, y1) = match p {
        None => return q,
        Some(point) => point,
    };
    let (x2, y2) = match q {
        None => return p,
        Some(point) => point,
    };
    if x1 == x2 {
        if y1 == y2 {
            if x1 == 0 {
                return None;
            }
            let slope = x1 ^ divf(y1, x1);
            let x3 = mulf(slope, slope) ^ slope;
            return Some((x3, mulf(x1, x1) ^ mulf(slope ^ 1, x3)));
        }
        assert_eq!(q, neg(p));
        return None;
    }
    let slope = divf(y1 ^ y2, x1 ^ x2);
    let x3 = mulf(slope, slope) ^ slope ^ x1 ^ x2;
    Some((x3, mulf(slope, x1 ^ x3) ^ x3 ^ y1))
}

fn subp(p: Point, q: Point) -> Point {
    addp(p, neg(q))
}

fn mulp(mut n: usize, mut p: Point) -> Point {
    let mut out = None;
    while n != 0 {
        if n & 1 != 0 {
            out = addp(out, p);
        }
        p = addp(p, p);
        n >>= 1;
    }
    out
}

fn on_curve(p: Point) -> bool {
    match p {
        None => true,
        Some((x, y)) => mulf(y, y) ^ mulf(x, y) == mulf(mulf(x, x), x) ^ 1,
    }
}

fn gp(pair: Pair, inverse: bool) -> Pair {
    let a = frob(pair.0, 1);
    let b = frob(pair.1, 1);
    if inverse {
        (subp(b, a), neg(a))
    } else {
        (neg(b), subp(a, b))
    }
}

fn iterate_gp(mut pair: Pair, n: usize, inverse: bool) -> Pair {
    for _ in 0..n {
        pair = gp(pair, inverse);
    }
    pair
}

fn cover(pair: Pair) -> Pair {
    // T(X,Y) = (X-(Frob-1)Y,[3]Y).
    (subp(pair.0, subp(frob(pair.1, 1), pair.1)), mulp(3, pair.1))
}

fn regular_affine(p: Point) -> bool {
    p.is_some_and(|(x, _)| x != 0)
}

fn binary_matrix_product(a: [[u8; 2]; 2], b: [[u8; 2]; 2]) -> [[u8; 2]; 2] {
    std::array::from_fn(|i| std::array::from_fn(|j| (a[i][0] * b[0][j]) ^ (a[i][1] * b[1][j])))
}

fn parse_inverse_columns(text: &str) -> Result<[Column; 2], String> {
    let heading = "## Complete stdout (exact bytes inside fence)\n```text\n";
    let (_, tail) = text
        .split_once(heading)
        .ok_or("missing unique stdout heading")?;
    if tail.contains(heading) {
        return Err("duplicate stdout heading".into());
    }
    let (stdout, _) = tail
        .split_once("\n```")
        .ok_or("unterminated stdout fence")?;
    let lines: Vec<_> = stdout.lines().collect();
    if lines.len() != 15
        || lines[0] != "ambient_pivots=[0, 2, 3, 4, 5]"
        || lines[1] != FORWARD_MATRIX
        || lines[7] != INVERSE_MATRIX
        || lines[13] != "enumerated_per_orientation=32768 common=[0, 513] inverse_controls=2"
        || lines[14] != "PASS: frozen F8 coefficient descent (not a geometric or Jacobian verdict)"
    {
        return Err("frozen orientation or receipt structure changed".into());
    }
    let mut inverse_columns = [[0; 45]; 2];
    for block in 0..2 {
        for column in 0..5 {
            let prefix = format!("ambient_column_{column}=[");
            let payload = lines[2 + 6 * block + column]
                .strip_prefix(&prefix)
                .and_then(|s| s.strip_suffix(']'))
                .ok_or("column label, order or brackets changed")?;
            let entries: Vec<u8> = payload
                .split(',')
                .map(|word| word.trim().parse::<u8>().map_err(|_| "invalid coefficient"))
                .collect::<Result<_, _>>()?;
            if entries.len() != 45 || entries.iter().any(|&a| a >= 8) {
                return Err("coefficient count or F8 domain changed".into());
            }
            if block == 1 && column < 2 {
                inverse_columns[column].copy_from_slice(&entries);
            }
        }
    }
    if inverse_columns != [PINNED_A, PINNED_B] {
        return Err("frozen inverse coefficient columns changed".into());
    }
    Ok(inverse_columns)
}

fn adds(a: Series, b: Series) -> Series {
    std::array::from_fn(|i| a[i] ^ b[i])
}

fn muls(a: Series, b: Series) -> Series {
    let mut out = [0; 3];
    for degree in 0..3 {
        for i in 0..=degree {
            out[degree] ^= mulf(a[i], b[degree - i]);
        }
    }
    out
}

fn invs(a: Series) -> Series {
    let mut out = [invf(a[0]), 0, 0];
    for degree in 1..3 {
        let mut coefficient = 0;
        for i in 1..=degree {
            coefficient ^= mulf(a[i], out[degree - i]);
        }
        out[degree] = divf(coefficient, a[0]);
    }
    assert_eq!(muls(a, out), [1, 0, 0]);
    out
}

#[derive(Clone, Copy, Default)]
struct Bases {
    // First index is the Hasse degree, not an iterated ordinary derivative.
    outer: [[u8; 3]; 3],
    inner: [[u8; 15]; 3],
}

fn affine_bases(p: Point) -> Bases {
    let (x0, y0) = p.expect("affine point required");
    assert_ne!(x0, 0, "x is not a regular local coordinate in this chart");
    let x = [x0, 1, 0];
    // Coefficients of y(x0+u) from y^2+xy=x^3+1, modulo u^3.
    let y1 = divf(mulf(x0, x0) ^ y0, x0);
    let y2 = divf(x0 ^ mulf(y1, y1) ^ y1, x0);
    let y = [y0, y1, y2];
    assert_eq!(
        adds(muls(y, y), muls(x, y)),
        adds(muls(muls(x, x), x), [1, 0, 0])
    );
    let z = muls(adds(y, [1, 0, 0]), invs(x));
    assert_eq!(adds(muls(z, z), z), adds(x, invs(x)));
    assert_eq!(z[1], 1 ^ powf(invf(x0), 2));
    assert_eq!(z[2], powf(invf(x0), 3) ^ mulf(z[1], z[1]));
    let mut powers = [[0; 3]; 8];
    powers[0] = [1, 0, 0];
    for i in 1..8 {
        powers[i] = muls(powers[i - 1], x);
    }
    let outer = [[1, 0, 0], x, z];
    let mut inner = [[0; 3]; 15];
    inner[..8].copy_from_slice(&powers);
    for i in 0..6 {
        inner[8 + i] = muls(powers[i], y);
    }
    inner[14] = z;
    Bases {
        outer: std::array::from_fn(|degree| std::array::from_fn(|i| outer[i][degree])),
        inner: std::array::from_fn(|degree| std::array::from_fn(|i| inner[i][degree])),
    }
}

fn matrix_eval(outer: &[u8; 3], column: &Column, inner: &[u8; 15]) -> u8 {
    let mut out = 0;
    for i in 0..3 {
        for j in 0..15 {
            out ^= mulf(mulf(outer[i], column[15 * i + j]), inner[j]);
        }
    }
    out
}

fn jet(column: &Column, left: &Bases, right: &Bases) -> Triple {
    [
        matrix_eval(&left.outer[0], column, &right.inner[0]),
        matrix_eval(&left.outer[1], column, &right.inner[0]),
        matrix_eval(&left.outer[0], column, &right.inner[1]),
    ]
}

fn quadratic(column: &Column, left: &Bases, right: &Bases) -> Triple {
    [
        matrix_eval(&left.outer[2], column, &right.inner[0]),
        matrix_eval(&left.outer[1], column, &right.inner[1]),
        matrix_eval(&left.outer[0], column, &right.inner[2]),
    ]
}

fn boundary_inputs() -> [(&'static str, Bases, Bases); 5] {
    // The frozen trivializations at O and P are inherited geometry premises.
    let mut inner_o = Bases::default();
    inner_o.inner[0][7] = 1;
    inner_o.inner[1][7] = 1;
    inner_o.inner[1][13] = 1;
    let mut outer_p = Bases::default();
    outer_p.outer[0] = [0, 0, 1];
    outer_p.outer[1] = [1, 0, 1];
    let mut inner_p = Bases::default();
    inner_p.inner[0][14] = 1;
    for i in [0, 8, 14] {
        inner_p.inner[1][i] = 1;
    }
    let q = affine_bases(Some((1, 0)));
    let nq = affine_bases(Some((1, 1)));
    [
        ("Q,O", q, inner_o),
        ("-Q,O", nq, inner_o),
        ("P,O", outer_p, inner_o),
        ("Q,P", q, inner_p),
        ("P,-Q", outer_p, nq),
    ]
}

fn decode_triple(raw: Triple, decode: &[Option<u8>; 64]) -> Triple {
    raw.map(|a| decode[usize::from(a)].expect("jet coefficient outside embedded F8"))
}

fn main() {
    for a in 0..64 {
        assert_eq!(powf(a, 64), a);
        if a != 0 {
            assert_eq!(mulf(a, invf(a)), 1);
        }
        for b in 0..64 {
            assert_eq!(mulf(a, b), mulf_reference(a, b));
        }
    }
    assert_eq!(powf(2, 63), 1);
    let roots: Vec<_> = (0..64)
        .filter(|&a| powf(a, 3) ^ powf(a, 2) ^ 1 == 0)
        .collect();
    assert_eq!(roots.len(), 3);
    let t = roots[0];
    let embed = |code: u8| -> u8 {
        assert!(code < 8);
        (code & 1) ^ (((code >> 1) & 1) * t) ^ (((code >> 2) & 1) * mulf(t, t))
    };
    let mut decode = [None; 64];
    for code in 0..8 {
        assert!(decode[usize::from(embed(code))].replace(code).is_none());
    }
    assert_eq!(
        (0..7)
            .map(|i| decode[usize::from(powf(t, i))].unwrap())
            .collect::<Vec<_>>(),
        [1, 2, 4, 5, 7, 3, 6]
    );

    let mut points = vec![None];
    for x in 0..64 {
        for y in 0..64 {
            if on_curve(Some((x, y))) {
                points.push(Some((x, y)));
            }
        }
    }
    assert_eq!(points.len(), 56);
    for &p in &points {
        assert_eq!(addp(p, neg(p)), None);
        for &q in &points {
            assert!(on_curve(addp(p, q)));
        }
    }
    let e8: BTreeSet<_> = points
        .iter()
        .copied()
        .filter(|&p| frob(p, 3) == p)
        .collect();
    assert_eq!(
        e8,
        BTreeSet::from([None, Some((1, 0)), Some((0, 1)), Some((1, 1))])
    );
    let order7: Vec<_> = points
        .iter()
        .copied()
        .filter(|&p| mulp(7, p).is_none())
        .collect();
    assert_eq!(order7.len(), 7);
    let x_codes: BTreeSet<_> = order7
        .iter()
        .filter_map(|p| p.map(|(x, _)| decode[usize::from(x)].unwrap()))
        .collect();
    assert_eq!(x_codes, BTreeSet::from([2, 4, 7]));
    assert!(order7.iter().all(|&p| frob(p, 2) == mulp(2, p)));
    let anti: Vec<_> = points
        .iter()
        .copied()
        .filter(|&p| addp(frob(p, 3), p).is_none())
        .collect();
    assert_eq!(anti.len(), 14);
    let mut fixed2 = BTreeSet::new();
    let mut fixed_wrong2 = BTreeSet::new();
    for &a in &points {
        for &b in &points {
            let pair = (a, b);
            if iterate_gp(pair, 2, false) == pair {
                fixed2.insert(pair);
            }
            if iterate_gp(pair, 2, true) == pair {
                fixed_wrong2.insert(pair);
            }
        }
    }
    assert_eq!((fixed2.len(), fixed_wrong2.len()), (7, 7));
    assert_eq!(
        fixed2
            .intersection(&fixed_wrong2)
            .copied()
            .collect::<BTreeSet<_>>(),
        BTreeSet::from([(None, None)])
    );
    assert!(fixed2.iter().all(|&(a, b)| b == mulp(5, a)));
    assert!(fixed_wrong2.iter().all(|&(a, b)| b == mulp(3, a)));
    for &(a, b) in &fixed2 {
        let x = mulp(2, a);
        let y = mulp(4, a);
        assert_eq!(cover((x, y)), (a, b));
    }
    let mut remaining = BTreeSet::new();
    for &a in &e8 {
        for &b in &e8 {
            if (a, b) != (None, None) {
                remaining.insert((a, b));
            }
        }
    }
    let mut degree3_orbits = Vec::new();
    while let Some(&pair) = remaining.iter().next() {
        let orbit: BTreeSet<_> = (0..3).map(|i| iterate_gp(pair, i, false)).collect();
        assert_eq!(orbit.len(), 3);
        assert_eq!(iterate_gp(pair, 3, false), pair);
        for entry in &orbit {
            assert!(remaining.remove(entry), "orbits must be disjoint");
        }
        degree3_orbits.push(orbit);
    }
    assert_eq!(degree3_orbits.len(), 5);

    // Explicitly connect the chosen source charts to all five target orbits.
    // Alternate representatives can have regular affine lifts; only the
    // chosen five representatives are all forced to use a boundary chart.
    let q = Some((1, 0));
    let nq = Some((1, 1));
    let p = Some((0, 1));
    let source_representatives = [(q, None), (nq, None), (p, None), (q, p), (p, nq)];
    let mut covered_degree3 = BTreeSet::new();
    let mut degree3_orbits_with_affine_lift = 0;
    for source in source_representatives {
        assert!(!regular_affine(source.0) || !regular_affine(source.1));
        let target = cover(source);
        let orbit: BTreeSet<_> = (0..3).map(|i| iterate_gp(target, i, false)).collect();
        assert_eq!(orbit.len(), 3);
        assert!(degree3_orbits.contains(&orbit));
        assert!(orbit.is_disjoint(&covered_degree3));
        covered_degree3.extend(orbit.iter().copied());
        let has_affine_lift = e8.iter().any(|&a| {
            e8.iter()
                .any(|&b| regular_affine(a) && regular_affine(b) && orbit.contains(&cover((a, b))))
        });
        degree3_orbits_with_affine_lift += usize::from(has_affine_lift);
        assert_eq!(has_affine_lift, source != (p, None));
    }
    assert_eq!(
        covered_degree3,
        degree3_orbits
            .iter()
            .flat_map(|orbit| orbit.iter().copied())
            .collect()
    );
    assert_eq!(covered_degree3.len(), 15);
    assert_eq!(degree3_orbits_with_affine_lift, 4);

    let inverse_columns = parse_inverse_columns(RECEIPT).expect("frozen coefficient receipt");
    let mut columns = [[0; 45]; 3];
    for i in 0..2 {
        columns[i] = inverse_columns[i].map(embed);
    }
    columns[2] = std::array::from_fn(|i| columns[0][i] ^ columns[1][i]);
    let expected_affine = [
        [[0, 0, 0], [5, 2, 4], [5, 2, 4]],
        [[6, 4, 7], [6, 4, 7], [0, 0, 0]],
        [[3, 7, 2], [0, 0, 0], [3, 7, 2]],
    ];
    let codes = [2, 4, 7];
    let singular_columns = [0, 2, 1];
    let expected_quadratics = [[5, 3, 5], [6, 5, 6], [3, 6, 3]];
    let expected_invariant = [[3, 5, 7], [5, 6, 2], [6, 3, 4]];
    let expected_slopes = [[14, 23], [23, 25], [14, 25]];
    // In the invariant frame (dx/x,dw/w), dT=H and dS=S0.
    // Arithmetic Galois is semilinear on these coefficients. It must not
    // be confused with the zero differential of the Frobenius isogeny.
    let h = [[1, 1], [0, 1]];
    let s0 = [[0, 1], [1, 1]];
    let s0_squared = binary_matrix_product(s0, s0);
    assert_eq!(binary_matrix_product(h, h), [[1, 0], [0, 1]]);
    assert_eq!(
        binary_matrix_product(binary_matrix_product(h, s0), h),
        s0_squared
    );
    assert_eq!(
        binary_matrix_product(binary_matrix_product(h, s0_squared), h),
        s0
    );
    let mut affine_results = [[[0; 3]; 3]; 3];
    let mut tangent_quadratics = [[0; 3]; 3];
    let mut invariant_quadratics = [[0; 3]; 3];
    let mut tangent_slopes = [[0; 2]; 3];
    let mut fixed_tangent_lines = 0;
    let mut wrong_tangent_action_rejections = 0;
    let mut affine_target_points = BTreeSet::new();
    for (row, code) in codes.into_iter().enumerate() {
        let xs: Vec<_> = order7
            .iter()
            .copied()
            .filter(|p| p.is_some_and(|(x, _)| x == embed(code)))
            .collect();
        assert_eq!(xs.len(), 2);
        assert_eq!(xs[1], neg(xs[0]));
        let mut sign_targets = Vec::new();
        for (sign, &xpoint) in xs.iter().enumerate() {
            let ypoint = addp(xpoint, xpoint);
            let target = cover((xpoint, ypoint));
            assert!(fixed2.contains(&target));
            assert!(affine_target_points.insert(target));
            sign_targets.push(target);
            let left = affine_bases(xpoint);
            let right = affine_bases(ypoint);
            for column in 0..3 {
                let actual = decode_triple(jet(&columns[column], &left, &right), &decode);
                assert_eq!(
                    actual, expected_affine[row][column],
                    "affine code={code} sign={sign} column={column}"
                );
                affine_results[row][column] = actual;
            }
            // Extension beyond the frozen first-jet replay: coefficients of
            // u^2, uv, v^2 obtained directly from local basis series.
            let raw_quad = quadratic(&columns[singular_columns[row]], &left, &right);
            let quad = decode_triple(raw_quad, &decode);
            assert_eq!(quad, expected_quadratics[row], "full Hasse tangent cone");
            assert_ne!(quad[1], 0);
            let x0 = xpoint.unwrap().0;
            let w0 = ypoint.unwrap().0;
            let invariant = [
                mulf(raw_quad[0], mulf(x0, x0)),
                mulf(raw_quad[1], mulf(x0, w0)),
                mulf(raw_quad[2], mulf(w0, w0)),
            ];
            let invariant_codes = decode_triple(invariant, &decode);
            assert_eq!(invariant_codes, expected_invariant[row]);
            // The v^2 coefficient is nonzero, excluding the line r=0.
            assert_ne!(invariant[2], 0);
            let slopes: Vec<_> = (0..64)
                .filter(|&slope| {
                    invariant[0]
                        ^ mulf(invariant[1], slope)
                        ^ mulf(invariant[2], mulf(slope, slope))
                        == 0
                })
                .collect();
            assert_eq!(slopes, expected_slopes[row]);
            for &slope in &slopes {
                // On a fixed degree-two target, lifted g^2 acts as S0 sigma^2.
                // It fixes a line individually iff (t^4,1+t^4) is proportional
                // to (1,t); stability of the unordered pair would not suffice.
                let fourth = powf(slope, 4);
                assert_ne!(fourth, 0);
                assert_eq!(1 ^ fourth, mulf(slope, fourth));
                fixed_tangent_lines += 1;
                // Matched wrong-orientation control: S0^2 sigma^2 fixes none.
                assert_ne!(1 ^ fourth, 0);
                assert_ne!(divf(1, 1 ^ fourth), slope);
                wrong_tangent_action_rejections += 1;
            }
            if sign == 0 {
                tangent_quadratics[row] = quad;
                invariant_quadratics[row] = invariant_codes;
                tangent_slopes[row].copy_from_slice(&slopes);
            } else {
                assert_eq!(quad, tangent_quadratics[row], "both lifted signs");
                assert_eq!(invariant_codes, invariant_quadratics[row]);
                assert_eq!(slopes, tangent_slopes[row]);
            }
        }
        assert_ne!(sign_targets[0], sign_targets[1]);
        assert_eq!(gp(sign_targets[0], false), sign_targets[1]);
        assert_eq!(gp(sign_targets[1], false), sign_targets[0]);
    }
    assert_eq!(
        affine_target_points,
        fixed2
            .iter()
            .copied()
            .filter(|&pair| pair != (None, None))
            .collect()
    );
    assert_eq!(fixed_tangent_lines, 12);
    assert_eq!(wrong_tangent_action_rejections, 12);

    let expected_boundary = [
        [[6, 0, 5], [5, 0, 3], [3, 0, 6]],
        [[6, 0, 5], [5, 0, 3], [3, 0, 6]],
        [[0, 6, 0], [0, 5, 0], [0, 3, 0]],
        [[5, 0, 5], [3, 0, 3], [6, 0, 6]],
        [[6, 6, 6], [5, 5, 5], [3, 3, 3]],
    ];
    let boundary = boundary_inputs();
    let mut boundary_results = [[[0; 3]; 3]; 5];
    for (row, (name, left, right)) in boundary.iter().enumerate() {
        for column in 0..3 {
            let actual = decode_triple(jet(&columns[column], left, right), &decode);
            assert_eq!(
                actual, expected_boundary[row][column],
                "boundary={name} column={column}"
            );
            assert_ne!(actual, [0, 0, 0]);
            boundary_results[row][column] = actual;
        }
    }
    // Retain the Python coordinate-membership assertion with its actual
    // meaning: all degree-three coordinates have x in {0,1} or are O.
    // x=1 is regular affine, so this alone is not a pole-chart certificate.
    assert!(degree3_orbits
        .iter()
        .flat_map(|orbit| orbit.iter())
        .all(|&(a, b)| [a, b]
            .iter()
            .all(|p| p.is_none_or(|(x, _)| x == 0 || x == 1))));

    // One deterministic machine-readable line. Numerical arrays are valid
    // JSON under Rust Debug formatting. Hash exact stdout externally.
    let affine_json = (0..3)
        .map(|row| format!("\"{}\":{:?}", codes[row], affine_results[row]))
        .collect::<Vec<_>>()
        .join(",");
    let boundary_json = (0..5)
        .map(|row| format!("\"{}\":{:?}", boundary[row].0, boundary_results[row]))
        .collect::<Vec<_>>()
        .join(",");
    let tangent_json = format!("{{\"coefficient_order\":[\"u2\",\"uv\",\"v2\"],\"quadratics\":{{\"2,A\":{:?},\"4,C\":{:?},\"7,B\":{:?}}},\"invariant_quadratics\":{{\"2,A\":{:?},\"4,C\":{:?},\"7,B\":{:?}}},\"f64_slopes\":{{\"2,A\":{:?},\"4,C\":{:?},\"7,B\":{:?}}},\"fixed_lines\":{fixed_tangent_lines},\"wrong_action_rejections\":{wrong_tangent_action_rejections}}}", tangent_quadratics[0], tangent_quadratics[1], tangent_quadratics[2], invariant_quadratics[0], invariant_quadratics[1], invariant_quadratics[2], tangent_slopes[0], tangent_slopes[1], tangent_slopes[2]);
    println!("replay_json={{\"field_root\":{t},\"e64\":{},\"e8\":{},\"order7\":{},\"anti\":{},\"fixed_g2\":{},\"fixed_wrong_g2\":{},\"intersection\":1,\"degree3_orbits\":{},\"affine_jets\":{{{affine_json}}},\"boundary_jets\":{{{boundary_json}}},\"tangent_extension\":{tangent_json},\"checks\":{{\"field_products\":4096,\"field_inverses\":63,\"group_closure_pairs\":3136,\"cover_lifts\":7,\"affine_sign_checks\":18,\"boundary_checks\":15,\"tangent_sign_checks\":6,\"chosen_boundary_representatives\":5,\"covered_degree3_points\":15,\"degree3_orbits_with_affine_lift\":{degree3_orbits_with_affine_lift},\"wrong_orientation_control\":true,\"chosen_pole_chart_control\":true}}}}", points.len(), e8.len(), order7.len(), anti.len(), fixed2.len(), fixed_wrong2.len(), degree3_orbits.len());
    println!(
        "PASS: frozen Rust orbit/jet replay and tangent controls (dimension-two control only)"
    );
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn frozen_receipt_is_accepted() {
        assert_eq!(
            parse_inverse_columns(RECEIPT).unwrap(),
            [PINNED_A, PINNED_B]
        );
    }

    #[test]
    fn swapped_orientation_is_rejected() {
        let changed = RECEIPT.replace(INVERSE_MATRIX, FORWARD_MATRIX);
        assert!(parse_inverse_columns(&changed).is_err());
    }

    #[test]
    fn changed_frozen_column_is_rejected() {
        let changed = RECEIPT.replace(
            "ambient_column_0=[6, 6, 6, 5",
            "ambient_column_0=[7, 6, 6, 5",
        );
        assert!(parse_inverse_columns(&changed).is_err());
    }

    #[test]
    fn out_of_field_column_is_rejected() {
        let changed = RECEIPT.replace(
            "ambient_column_0=[6, 6, 6, 5",
            "ambient_column_0=[8, 6, 6, 5",
        );
        assert!(parse_inverse_columns(&changed).is_err());
    }

    #[test]
    fn wrong_column_order_is_rejected() {
        let changed = RECEIPT.replace("ambient_column_1=", "ambient_column_0=");
        assert!(parse_inverse_columns(&changed).is_err());
    }

    #[test]
    fn truncated_stdout_is_rejected() {
        let changed = RECEIPT
            .lines()
            .filter(|line| !line.starts_with("ambient_column_4="))
            .collect::<Vec<_>>()
            .join("\n");
        assert!(parse_inverse_columns(&changed).is_err());
    }
}
