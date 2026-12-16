"use strict";

// Use the unscaled z variable to keep every finite identity integral.
const {slopeLoss} = require("./slope_loss.cjs");

function part(n) {
  return n & -n;
}

function binaryFactors(h, limit) {
  const p = Array(limit + 1).fill(0n), b = p.slice();
  p[0] = b[0] = 1n;
  for (const step of [1, ...powers(limit)]) {
    for (let color = 0; color < h; color++) {
      for (let i = limit; i >= step; i--) p[i] -= p[i-step];
      for (let i = step; i <= limit; i++) b[i] += b[i-step];
    }
  }
  // Independently check x P'/P from its dyadic divisor sum.
  for (let i = 1; i <= limit; i++) {
    let lhs = BigInt(i) * p[i];
    for (let j = 1; j <= i; j++) lhs += 2n * h * part(BigInt(j)) * p[i-j];
    if (lhs || b[i] < b[i-1]) throw Error("binary factors");
  }
  return {p, b};
}

function* powers(limit) {
  for (let j = 1; j <= limit; j *= 2) yield j;
}

function check(q, N) {
  const h = part(q*q - 1n) / 8n;
  const {p, b} = binaryFactors(h, N);
  const law = slopeLoss(q, N);
  const y = [0n];
  for (let m = 1; m <= 2*N; m++) y.push(part(q ** BigInt(m) - 1n));
  for (let m = 1; m <= N; m++) {
    const lost = (y[m] * (y[m]-1n) + y[2*m] - y[m]) / 2n;
    if (lost !== y[m] * 2n * h * part(BigInt(m))) throw Error("quadratic term");
  }
  const H = law.map((row, n) => row.map((c, j) => c - q * (law[n-1]?.[j] || 0n)));
  // g[n][j] is [z^n u^j] H(z,u) P(Quz^2).
  const g = H.map((row, n) => row.map((c, j) => {
    for (let i = 1; i <= j && 2*i <= n; i++) {
      c += p[i] * q ** BigInt(i) * (H[n-2*i][j-i] || 0n);
    }
    return c;
  }));
  for (let n = 0; n <= N; n++) {
    const expected = n % 2 ? 0n : p[n/2] * q ** BigInt(n/2);
    if (g[n].reduce((a,b) => a+b) !== expected) throw Error("normalization");
  }

  // Check the diagonal identity for P_N(j)-P_d(j) after multiplying
  // by Q^N. This is an exact finite difference, with both parities.
  let checked = 0;
  for (let d = 0; d < N; d++) {
    for (let j = 0; j <= Math.floor(N/2); j++) {
      const delta = d - 2*j;
      let sum = 0n;
      for (let r = 1; r <= N-d; r++) {
        let coeff = 0n;
        for (let l = 0; l <= j; l++) {
          const term = g[delta+r+2*l]?.[l] || 0n;
          if (term) coeff += b[j-l] * q ** BigInt(j-l) * term;
        }
        sum = q * sum + coeff;
      }
      const target = law[N][j] - q ** BigInt(N-d) * (law[d][j] || 0n);
      if (sum !== target) throw Error("diagonal difference");
      checked++;
    }
  }
  return checked;
}

const fields = [3n, 5n, 7n, 9n, 17n, 31n];
let total = 0;
for (const q of fields) total += check(q, 48);
console.log("fields", fields.length, "exact diagonal differences", total);
