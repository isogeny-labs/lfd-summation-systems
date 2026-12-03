fn mulm(a: u64, b: u64, p: u64) -> u64 {
    ((a as u128 * b as u128) % p as u128) as u64
}
fn addm(a: u64, b: u64, p: u64) -> u64 {
    let s = a + b;
    if s >= p {
        s - p
    } else {
        s
    }
}
fn subm(a: u64, b: u64, p: u64) -> u64 {
    if a >= b {
        a - b
    } else {
        a + p - b
    }
}
fn powm(mut a: u64, mut e: u64, p: u64) -> u64 {
    let mut r = 1 % p;
    a %= p;
    while e > 0 {
        if e & 1 == 1 {
            r = mulm(r, a, p);
        }
        a = mulm(a, a, p);
        e >>= 1;
    }
    r
}
fn inv(a: u64, p: u64) -> u64 {
    assert!(a % p != 0, "inverse of 0");
    powm(a, p - 2, p)
}

#[derive(Clone, Copy)]
struct Curve {
    p: u64,
    a: u64,
    b: u64,
}

/// S_3(x1, x2, X) as [C, B, A] (coefficients of X^0, X^1, X^2).
fn s3_in_x(c: Curve, x1: u64, x2: u64) -> [u64; 3] {
    let p = c.p;
    let d = subm(x1, x2, p);
    let a2 = mulm(d, d, p);
    let s = addm(x1, x2, p);
    let pr = mulm(x1, x2, p);
    let b1 = addm(mulm(s, addm(pr, c.a, p), p), mulm(2, c.b, p), p);
    let b1 = subm(0, mulm(2, b1, p), p);
    let e = subm(pr, c.a, p);
    let c0 = subm(mulm(e, e, p), mulm(mulm(4, c.b, p), s, p), p);
    [c0, b1, a2]
}

fn det_mod(mut m: Vec<Vec<u64>>, p: u64) -> u64 {
    let n = m.len();
    let mut det = 1u64;
    for col in 0..n {
        let Some(piv) = (col..n).find(|&r| m[r][col] != 0) else {
            return 0;
        };
        if piv != col {
            m.swap(piv, col);
            det = subm(0, det, p);
        }
        det = mulm(det, m[col][col], p);
        let iv = inv(m[col][col], p);
        for r in col + 1..n {
            if m[r][col] != 0 {
                let f = mulm(m[r][col], iv, p);
                for c2 in col..n {
                    let v = mulm(f, m[col][c2], p);
                    m[r][c2] = subm(m[r][c2], v, p);
                }
            }
        }
    }
    det
}

/// Sylvester resultant of f (formal degree len-1) and g (formal degree len-1),
/// coefficients low to high.
fn resultant(f: &[u64], g: &[u64], p: u64) -> u64 {
    let (df, dg) = (f.len() - 1, g.len() - 1);
    let n = df + dg;
    let mut m = vec![vec![0u64; n]; n];
    for r in 0..dg {
        for i in 0..=df {
            m[r][r + i] = f[df - i];
        }
    }
    for r in 0..df {
        for i in 0..=dg {
            m[dg + r][r + i] = g[dg - i];
        }
    }
    det_mod(m, p)
}

/// Coefficients (low to high) of the polynomial of degree ≤ d through
/// (X, vals[X]) for X = 0..=d.
fn interpolate(vals: &[u64], p: u64) -> Vec<u64> {
    let n = vals.len();
    let mut m: Vec<Vec<u64>> = (0..n)
        .map(|x| {
            let mut row: Vec<u64> = (0..n).map(|j| powm(x as u64, j as u64, p)).collect();
            row.push(vals[x]);
            row
        })
        .collect();
    for col in 0..n {
        let piv = (col..n).find(|&r| m[r][col] != 0).unwrap();
        m.swap(piv, col);
        let iv = inv(m[col][col], p);
        for c2 in col..=n {
            m[col][c2] = mulm(m[col][c2], iv, p);
        }
        for r in 0..n {
            if r != col && m[r][col] != 0 {
                let f = m[r][col];
                for c2 in col..=n {
                    let v = mulm(f, m[col][c2], p);
                    m[r][c2] = subm(m[r][c2], v, p);
                }
            }
        }
    }
    (0..n).map(|r| m[r][n]).collect()
}

/// S_n(xs) for n = xs.len() >= 3, by
/// S_n(x1..xn) = Res_X(S_3(x1, x2, X), S_{n-1}(x3..xn, X)).
fn s_val(c: Curve, xs: &[u64]) -> u64 {
    let p = c.p;
    let n = xs.len();
    assert!(n >= 3);
    if n == 3 {
        let [c0, c1, c2] = s3_in_x(c, xs[0], xs[1]);
        let x = xs[2];
        return addm(addm(c0, mulm(c1, x, p), p), mulm(c2, mulm(x, x, p), p), p);
    }
    let f = s3_in_x(c, xs[0], xs[1]);
    let d = 1usize << (n - 3); // degree of S_{n-1} in its last variable
    let mut args: Vec<u64> = xs[2..].to_vec();
    args.push(0);
    let vals: Vec<u64> = (0..=d)
        .map(|x| {
            *args.last_mut().unwrap() = x as u64;
            s_val(c, &args)
        })
        .collect();
    let g = if n == 4 {
        // S_3(x3, x4, X) directly (degree 2 in X)
        s3_in_x(c, xs[2], xs[3]).to_vec()
    } else {
        interpolate(&vals, p)
    };
    let _ = vals;
    resultant(&f, &g, p)
}

