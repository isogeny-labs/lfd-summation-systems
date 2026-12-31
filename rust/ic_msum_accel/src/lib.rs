//! Zero-dependency native Rust kernels for `csd/ic_bounds_msum.py`.
//!
//! Implements exact finite-field Gaussian elimination and batched Sylvester
//! resultant grid evaluation over prime fields F_p (p < 2^63) and binary
//! extension fields F_{2^n} (represented via BinOps log/antilog tables).

use std::slice;

#[inline]
fn mod_inv_u64(a: u64, p: u64) -> u64 {
    // Extended Euclidean algorithm for 0 < a < p.
    let mut t: i128 = 0;
    let mut new_t: i128 = 1;
    let mut r: i128 = p as i128;
    let mut new_r: i128 = (a % p) as i128;
    while new_r != 0 {
        let q = r / new_r;
        let tmp_t = t - q * new_t;
        t = new_t;
        new_t = tmp_t;
        let tmp_r = r - q * new_r;
        r = new_r;
        new_r = tmp_r;
    }
    if t < 0 {
        t += p as i128;
    }
    t as u64
}

#[inline]
fn det_prime_in_place(p: u64, n: usize, m: &mut [u64]) -> u64 {
    if n == 0 {
        return 1 % p;
    }
    let p128 = p as u128;
    let mut d: u128 = 1;
    let mut nz_cols: Vec<(usize, u64)> = Vec::with_capacity(n);

    for c in 0..n {
        let mut piv = None;
        for r in c..n {
            if m[r * n + c] != 0 {
                piv = Some(r);
                break;
            }
        }
        let Some(piv_r) = piv else {
            return 0;
        };
        if piv_r != c {
            let row_c = c * n;
            let row_p = piv_r * n;
            for j in c..n {
                m.swap(row_c + j, row_p + j);
            }
            d = if d == 0 { 0 } else { p128 - d };
        }
        let row_c = c * n;
        let pv = m[row_c + c];
        d = (d * (pv as u128)) % p128;
        if c + 1 == n {
            break;
        }
        let ip = mod_inv_u64(pv, p) as u128;
        nz_cols.clear();
        for j in (c + 1)..n {
            let v = m[row_c + j];
            if v != 0 {
                nz_cols.push((j, v));
            }
        }
        if nz_cols.is_empty() {
            continue;
        }
        for r in (c + 1)..n {
            let row_r = r * n;
            let fc = m[row_r + c];
            if fc != 0 {
                let f = ((fc as u128) * ip) % p128;
                for &(j, rcj) in &nz_cols {
                    let sub = (f * (rcj as u128)) % p128;
                    let cur = m[row_r + j] as u128;
                    m[row_r + j] = if cur >= sub {
                        (cur - sub) as u64
                    } else {
                        (cur + p128 - sub) as u64
                    };
                }
            }
        }
    }
    (d % p128) as u64
}

#[inline]
fn det_bin_in_place(order: u32, exp: &[u32], log: &[u32], n: usize, m: &mut [u32]) -> u32 {
    if n == 0 {
        return 1;
    }
    let mut log_d: u32 = 0;
    let mut nz_cols: Vec<(usize, u32)> = Vec::with_capacity(n);

    for c in 0..n {
        let mut piv = None;
        for r in c..n {
            if m[r * n + c] != 0 {
                piv = Some(r);
                break;
            }
        }
        let Some(piv_r) = piv else {
            return 0;
        };
        if piv_r != c {
            let row_c = c * n;
            let row_p = piv_r * n;
            for j in c..n {
                m.swap(row_c + j, row_p + j);
            }
        }
        let row_c = c * n;
        let pv = m[row_c + c] as usize;
        let lpv = log[pv];
        log_d += lpv;
        if log_d >= order {
            log_d -= order;
        }
        if c + 1 == n {
            break;
        }
        let lip = order - lpv;
        nz_cols.clear();
        for j in (c + 1)..n {
            let v = m[row_c + j];
            if v != 0 {
                nz_cols.push((j, log[v as usize]));
            }
        }
        if nz_cols.is_empty() {
            continue;
        }
        for r in (c + 1)..n {
            let row_r = r * n;
            let fc = m[row_r + c];
            if fc != 0 {
                let mut lf = log[fc as usize] + lip;
                if lf >= order {
                    lf -= order;
                }
                for &(j, lj) in &nz_cols {
                    m[row_r + j] ^= exp[(lf + lj) as usize];
                }
            }
        }
    }
    exp[log_d as usize]
}

/// Determinant of an n x n matrix over F_p (row-major, modified in place).
///
/// # Safety
/// `mat` must point to `n * n` valid `u64` entries in `[0, p)`.
#[no_mangle]
pub unsafe extern "C" fn msum_det_prime(p: u64, n: usize, mat: *mut u64) -> u64 {
    if p <= 1 || mat.is_null() {
        return 0;
    }
    let m = unsafe { slice::from_raw_parts_mut(mat, n * n) };
    det_prime_in_place(p, n, m)
}

/// Determinant of an n x n matrix over F_{2^k} using BinOps exp/log tables.
///
/// # Safety
/// `exp` must have length `2 * order`, `log` length `order + 1`, `mat` length `n * n`.
#[no_mangle]
pub unsafe extern "C" fn msum_det_bin(
    order: u32,
    exp: *const u32,
    log: *const u32,
    n: usize,
    mat: *mut u32,
) -> u32 {
    if order == 0 || exp.is_null() || log.is_null() || mat.is_null() {
        return 0;
    }
    let exp_s = unsafe { slice::from_raw_parts(exp, (2 * order) as usize) };
    let log_s = unsafe { slice::from_raw_parts(log, (order + 1) as usize) };
    let m = unsafe { slice::from_raw_parts_mut(mat, n * n) };
    det_bin_in_place(order, exp_s, log_s, n, m)
}

/// Batched Sylvester resultant grid over F_p.
///
/// `f_highs` has `n_pref` polynomials of length `df + 1` (highest formal degree first).
/// `g_highs` has `n_suff` polynomials of length `dg + 1` (highest formal degree first).
/// Writes `out[ip * n_suff + isuf] = Res(f_ip, g_isuf) mod p`.
///
/// # Safety
/// All pointers must be valid for their declared lengths.
#[no_mangle]
pub unsafe extern "C" fn msum_sylvester_grid_prime(
    p: u64,
    df: usize,
    dg: usize,
    n_pref: usize,
    f_highs: *const u64,
    n_suff: usize,
    g_highs: *const u64,
    out: *mut i64,
) -> i32 {
    if p <= 1 || f_highs.is_null() || g_highs.is_null() || out.is_null() {
        return -1;
    }
    let flen = df + 1;
    let glen = dg + 1;
    let sz = df + dg;
    let fs = unsafe { slice::from_raw_parts(f_highs, n_pref * flen) };
    let gs = unsafe { slice::from_raw_parts(g_highs, n_suff * glen) };
    let out_s = unsafe { slice::from_raw_parts_mut(out, n_pref * n_suff) };

    let mut mat = vec![0u64; sz * sz];
    for ip in 0..n_pref {
        let fh = &fs[ip * flen..(ip + 1) * flen];
        for isuf in 0..n_suff {
            let gh = &gs[isuf * glen..(isuf + 1) * glen];
            mat.fill(0);
            for i in 0..dg {
                let row = i * sz + i;
                mat[row..row + flen].copy_from_slice(fh);
            }
            for i in 0..df {
                let row = (dg + i) * sz + i;
                mat[row..row + glen].copy_from_slice(gh);
            }
            out_s[ip * n_suff + isuf] = det_prime_in_place(p, sz, &mut mat) as i64;
        }
    }
    0
}

/// Batched Sylvester resultant truth table over F_{2^k}.
///
/// Writes `out[isuf * n_pref + ip] = Res(f_ip, g_isuf)` (little-endian mask layout).
///
/// # Safety
/// All pointers must be valid for their declared lengths.
#[no_mangle]
pub unsafe extern "C" fn msum_sylvester_grid_bin(
    order: u32,
    exp: *const u32,
    log: *const u32,
    df: usize,
    dg: usize,
    n_pref: usize,
    f_highs: *const u32,
    n_suff: usize,
    g_highs: *const u32,
    out: *mut u64,
) -> i32 {
    if order == 0
        || exp.is_null()
        || log.is_null()
        || f_highs.is_null()
        || g_highs.is_null()
        || out.is_null()
    {
        return -1;
    }
    let exp_s = unsafe { slice::from_raw_parts(exp, (2 * order) as usize) };
    let log_s = unsafe { slice::from_raw_parts(log, (order + 1) as usize) };
    let flen = df + 1;
    let glen = dg + 1;
    let sz = df + dg;
    let fs = unsafe { slice::from_raw_parts(f_highs, n_pref * flen) };
    let gs = unsafe { slice::from_raw_parts(g_highs, n_suff * glen) };
    let out_s = unsafe { slice::from_raw_parts_mut(out, n_pref * n_suff) };

    let mut mat = vec![0u32; sz * sz];
    for isuf in 0..n_suff {
        let gh = &gs[isuf * glen..(isuf + 1) * glen];
        let base = isuf * n_pref;
        for ip in 0..n_pref {
            let fh = &fs[ip * flen..(ip + 1) * flen];
            mat.fill(0);
            for i in 0..dg {
                let row = i * sz + i;
                mat[row..row + flen].copy_from_slice(fh);
            }
            for i in 0..df {
                let row = (dg + i) * sz + i;
                mat[row..row + glen].copy_from_slice(gh);
            }
            out_s[base + ip] = det_bin_in_place(order, exp_s, log_s, sz, &mut mat) as u64;
        }
    }
    0
}

/// Fast m=3, j=2 binary truth table kernel over F_{2^k}.
///
/// `abc1` has `n_pref * 3` entries `[A, B, C]`; `abc2` has `n_suff * 3` entries `[A2, B2, C2]`.
/// Writes `out[i2 * n_pref + ip] = u^2 ^ (v * w)`.
///
/// # Safety
/// All pointers must be valid for their declared lengths.
#[no_mangle]
pub unsafe extern "C" fn msum_binary_m3_truth(
    order: u32,
    exp: *const u32,
    log: *const u32,
    n_pref: usize,
    abc1: *const u32,
    n_suff: usize,
    abc2: *const u32,
    out: *mut u64,
) -> i32 {
    if order == 0
        || exp.is_null()
        || log.is_null()
        || abc1.is_null()
        || abc2.is_null()
        || out.is_null()
    {
        return -1;
    }
    let exp_s = unsafe { slice::from_raw_parts(exp, (2 * order) as usize) };
    let log_s = unsafe { slice::from_raw_parts(log, (order + 1) as usize) };
    let t1 = unsafe { slice::from_raw_parts(abc1, n_pref * 3) };
    let t2 = unsafe { slice::from_raw_parts(abc2, n_suff * 3) };
    let out_s = unsafe { slice::from_raw_parts_mut(out, n_pref * n_suff) };

    for i2 in 0..n_suff {
        let a2 = t2[i2 * 3];
        let b2 = t2[i2 * 3 + 1];
        let c2 = t2[i2 * 3 + 2];
        let la2 = if a2 != 0 {
            Some(log_s[a2 as usize])
        } else {
            None
        };
        let lb2 = if b2 != 0 {
            Some(log_s[b2 as usize])
        } else {
            None
        };
        let lc2 = if c2 != 0 {
            Some(log_s[c2 as usize])
        } else {
            None
        };
        let base = i2 * n_pref;
        for ip in 0..n_pref {
            let a = t1[ip * 3];
            let b = t1[ip * 3 + 1];
            let c = t1[ip * 3 + 2];
            let u1 = match (a != 0, lc2) {
                (true, Some(l)) => exp_s[(log_s[a as usize] + l) as usize],
                _ => 0,
            };
            let u2 = match (c != 0, la2) {
                (true, Some(l)) => exp_s[(log_s[c as usize] + l) as usize],
                _ => 0,
            };
            let v1 = match (a != 0, lb2) {
                (true, Some(l)) => exp_s[(log_s[a as usize] + l) as usize],
                _ => 0,
            };
            let v2 = match (b != 0, la2) {
                (true, Some(l)) => exp_s[(log_s[b as usize] + l) as usize],
                _ => 0,
            };
            let w1 = match (b != 0, lc2) {
                (true, Some(l)) => exp_s[(log_s[b as usize] + l) as usize],
                _ => 0,
            };
            let w2 = match (c != 0, lb2) {
                (true, Some(l)) => exp_s[(log_s[c as usize] + l) as usize],
                _ => 0,
            };
            let u = u1 ^ u2;
            let v = v1 ^ v2;
            let w = w1 ^ w2;
            let usq = if u == 0 {
                0
            } else {
                exp_s[(log_s[u as usize] << 1) as usize]
            };
            let vw = if v == 0 || w == 0 {
                0
            } else {
                exp_s[(log_s[v as usize] + log_s[w as usize]) as usize]
            };
            out_s[base + ip] = (usq ^ vw) as u64;
        }
    }
    0
}

#[cfg(test)]
mod tests {
    use super::*;

    #[test]
    fn test_det_prime_and_mod_inv() {
        let p = 97u64;
        for a in 1..p {
            assert_eq!((a * mod_inv_u64(a, p)) % p, 1);
        }
        // [[3, 5], [7, 11]] => 33 - 35 = -2 = 95 mod 97
        let mut m = [3u64, 5, 7, 11];
        assert_eq!(det_prime_in_place(p, 2, &mut m), 95);
        // Singular matrix
        let mut sing = [2u64, 4, 6, 1, 2, 3, 5, 7, 9];
        assert_eq!(det_prime_in_place(p, 3, &mut sing), 0);
    }

    #[test]
    fn test_det_bin_gf16() {
        // GF(2^4) / (x^4 + x + 1), primitive element x = 2
        let order = 15u32;
        let mut exp = [0u32; 30];
        let mut log = [0u32; 16];
        let mut x = 1u32;
        for i in 0..15 {
            exp[i] = x;
            exp[i + 15] = x;
            log[x as usize] = i as u32;
            x <<= 1;
            if x & 16 != 0 {
                x ^= 0b10011;
            }
        }
        // [[1, 2], [3, 4]] => 1*4 ^ 2*3 = 4 ^ 6 = 2
        let mut m = [1u32, 2, 3, 4];
        assert_eq!(det_bin_in_place(order, &exp, &log, 2, &mut m), 2);
    }
}
