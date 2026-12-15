"use strict";

// Exact coefficients of z^degree u^loss. Each row is a polynomial in u.
function triangle(d) {
  return Array.from({length: d + 1}, (_, n) => Array(n + 1).fill(0n));
}

function accumulate(out, a, b, sign) {
  for (let i = 0; i < a.length; i++) {
    if (!a[i]) continue;
    for (let j = 0; j < b.length; j++) {
      if (b[j]) out[i+j] += sign * a[i] * b[j];
    }
  }
}

function exact(n, d) {
  if (n % d) throw Error("inexact coefficient");
  return n / d;
}

function dyadicPart(x) {
  return x & -x;
}

// One orbit of odd components, represented by one component and the
// return map x -> x^q on its dyadic labels. n is local size before scaling.
function block(q, limit) {
  const cycles = [];
  let previous = 0n;
  for (let t = 1; t <= limit; t *= 2) {
    const fixed = dyadicPart(q ** BigInt(t) - 1n);
    cycles.push([t, fixed - previous]); // t times the number of t-cycles
    previous = fixed;
  }
  const rows = triangle(limit);
  rows[0][0] = 1n;
  let last = Array(limit + 1).fill(0n);
  for (let h = 1; h <= limit; h++) {
    // Restrict each cycle's common multiplicity to 0..h.
    const log = Array(limit + 1).fill(0n);
    for (const [t, labels] of cycles) {
      for (let j = t; j <= limit; j += t) log[j] += labels;
      const step = (h + 1) * t;
      for (let j = step; j <= limit; j += step) log[j] -= BigInt(h + 1) * labels;
    }
    const counts = [1n];
    for (let n = 1; n <= limit; n++) {
      let total = 0n;
      for (let j = 1; j <= n; j++) total += log[j] * counts[n-j];
      counts.push(exact(total, BigInt(n)));
      if (n >= h) rows[n][n-h] = counts[n] - last[n];
    }
    last = counts;
  }
  return rows;
}

// Add copies * z*A'(z)/A(z), with z and u both replaced by their m-th powers.
function addBlock(log, rows, m, copies) {
  const local = triangle(rows.length - 1);
  for (let n = 1; n < rows.length; n++) {
    local[n] = rows[n].map(c => BigInt(n) * c);
    for (let i = 1; i < n; i++) accumulate(local[n], local[i], rows[n-i], -1n);
    for (let j = 0; j <= n; j++) {
      log[m*n][m*j] += BigInt(m) * copies * local[n][j];
    }
  }
}

function slopeLoss(Q, d) {
  if (typeof Q !== "bigint" || Q < 3n || !(Q & 1n) ||
      !Number.isSafeInteger(d) || d < 0) throw RangeError("field or degree");
  const log = triangle(d), zero = triangle(d);
  zero[0][0] = 1n;
  for (let n = 1; n <= d; n++) zero[n][n-1] = 1n;
  addBlock(log, zero, 1, 1n);
  const elements = [0n];
  let q = 1n;
  for (let m = 1; m <= d; m++) {
    q *= Q;
    let count = (q - 1n) / dyadicPart(q - 1n);
    for (let j = 1; j < m; j++) if (m % j === 0) count -= elements[j];
    elements.push(count);
    if (count) addBlock(log, block(q, Math.floor(d / m)), m, exact(count, BigInt(m)));
  }
  const out = triangle(d);
  out[0][0] = 1n;
  for (let n = 1; n <= d; n++) {
    for (let j = 1; j <= n; j++) accumulate(out[n], log[j], out[n-j], 1n);
    out[n] = out[n].map(c => exact(c, BigInt(n)));
    if (out[n].some(c => c < 0n) || out[n].reduce((a,b) => a+b) !== Q ** BigInt(n)) {
      throw Error("invalid mass");
    }
  }
  return out;
}

module.exports = {slopeLoss};
