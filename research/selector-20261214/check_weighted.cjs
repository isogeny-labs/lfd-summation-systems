"use strict";

// Coefficients for P and 1/P by log derivatives. Here P is the
// binary partition factor of sharp_rate.md.
const {slopeLoss} = require("./slope_loss.cjs");

function partition(h, n, sign) {
  const values = [1n];
  for (let i = 1; i <= n; i++) {
    let total = 0n;
    for (let j = 1; j <= i; j++) {
      const x = BigInt(j);
      total += (x & -x) * values[i-j];
    }
    total *= 2n * h * sign;
    if (total % BigInt(i)) throw Error("partition division");
    values.push(total / BigInt(i));
  }
  return values;
}

// t=a/b=sqrt(Q/W), W=Q b²/a². Scale the coefficients of
// H(t x/Q, W y) P(y x²) by D^n at x-degree n to use integers.
function diagonal(q, law, a, b) {
  const N = law.length - 1;
  const square = q*q - 1n;
  const h = (square & -square) / 8n;
  const p = partition(h, N, -1n), inv = partition(h, N, 1n);
  const Y = q*b*b, D = b*q*a*a;
  if (!(b < a && a*a < Y)) throw Error("weight outside the open interval");
  const H = law.map((row, i) => row.map((value, j) => {
    const c = value - q * (law[i-1]?.[j] || 0n);
    return c * a ** BigInt(3*i-2*j) * Y ** BigInt(j);
  }));
  const F = H.map((row, n) => row.map((value, j) => {
    for (let k = 1; k <= j && 2*k <= n; k++) {
      value += p[k] * D ** BigInt(2*k) * (H[n-2*k][j-k] || 0n);
    }
    return value;
  }));

  let cases = 0;
  for (let d = 0; d < N; d++) {
    const M = Math.floor(d / 2);
    let absolute = 0n, direct = 0n;
    for (let j = 0; j <= N; j++) {
      const delta = d - 2*j;
      let sum = 0n;
      for (let r = 1; r <= N-d; r++) {
        for (let l = 0; l <= j; l++) {
          const i = delta + r + 2*l;
          const term = F[i]?.[l];
          if (term) {
            sum += b ** BigInt(r) * a ** BigInt(N-r) *
              inv[j-l] * term * D ** BigInt(N-i);
          }
        }
      }
      // Clear D^N a^N on t^d W^j (p_N(j) - p_d(j)).
      const diff = law[N][j] - q ** BigInt(N-d) * (law[d][j] || 0n);
      const target = diff * a ** BigInt(3*N+d-2*j) * b ** BigInt(N-d) * Y ** BigInt(j);
      if (sum !== target) throw Error("diagonal at " + [q, a, b, d, j]);
      absolute += sum < 0n ? -sum : sum;
      direct += (diff < 0n ? -diff : diff) * Y ** BigInt(j) * a ** BigInt(2*(N-j));
      cases++;
    }
    // Include the common b_M denominator in the normalized result.
    const den = (D*a) ** BigInt(N) * inv[M];
    const otherDen = (q*a*a) ** BigInt(N) * b ** BigInt(d) * inv[M];
    if (absolute * otherDen !== direct * a ** BigInt(d) * den) throw Error("norm");
  }
  return cases;
}

let cases = 0;
for (const q of [3n, 5n, 7n, 9n, 17n, 31n]) {
  const law = slopeLoss(q, 32);
  for (const [a,b] of [[4n,3n], [3n,2n], [17n,16n]]) {
    cases += diagonal(q, law, a, b);
  }
}
console.log("exact weighted differences", cases);
