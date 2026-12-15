"use strict";

const {slopeLoss} = require("./slope_loss.cjs");

// c has one fewer unit color than b. Compute both by coin change.
function partitions(h, N) {
  const c = Array(N+1).fill(0n);
  c[0] = 1n;
  for (let step = 1; step <= N; step *= 2) {
    const colors = step === 1 ? 2*h - 1 : h;
    for (let j = 0; j < colors; j++) {
      for (let i = step; i <= N; i++) c[i] += c[i-step];
    }
  }
  const b = [1n];
  for (let i = 1; i <= N; i++) b.push(b[i-1] + c[i]);
  const log = Array(N+1).fill(0n);
  for (let step = 1; step <= N; step *= 2) {
    const cols = BigInt(step === 1 ? 2*h - 1 : h);
    const partial = Array(step).fill(0n);
    for (let n = 0; n <= N; n++) {
      if (n >= step) {
        const rectangle = BigInt(step) * partial[n % step];
        if (rectangle < b[n-step] || rectangle > b[n-1] ||
            b[n-step] < b[n] - BigInt(step)*c[n]) throw Error("rectangles");
        log[n] += cols * rectangle;
      }
      partial[n % step] += c[n];
    }
  }
  for (let n = 1; n <= N; n++) {
    if (c[n] < c[n-1] || log[n] !== BigInt(n) * c[n]) throw Error("log derivative");
  }
  return {b, c};
}

// Recover the coefficients of H(z,u)P(Quz²) by triangular division.
// The finite signed target is Q^N times the difference p_N(j)-p_d(j).
function replacement(q, N) {
  const law = slopeLoss(q, N);
  const square = q*q - 1n;
  const {b, c} = partitions(Number((square & -square)/8n), N);
  const g = [];
  for (let n = 0; n <= N; n++) {
    g.push(law[n].map((x, l) => {
      let v = x - q * (law[n-1]?.[l] || 0n);
      for (let k = 1; k <= l && 2*k <= n; k++) {
        v -= b[k] * q ** BigInt(k) * (g[n-2*k][l-k] || 0n);
      }
      return v;
    }));
  }
  let cases = 0;
  for (let d = 0; d < N; d++) {
    const M = Math.floor(d/2);
    for (let j = 0; j <= M; j++) {
      const delta = d - 2*j;
      let approx = 0n, bound = 0n;
      for (let r = 1; r <= N-d; r++) {
        // Include l>j in the approximation. Its original b coefficient is zero.
        for (let l = 0; delta+r+2*l <= N; l++) {
          const term = g[delta+r+2*l][l] * q ** BigInt(N-d-r+j-l);
          approx += b[j]*term;
          bound += BigInt(l) * c[M] * (term < 0n ? -term : term);
        }
      }
      const diff = law[N][j] - q ** BigInt(N-d) * law[d][j] - approx;
      if (diff < -bound || diff > bound) throw Error("replacement");
      cases++;
    }
  }
  return cases;
}

function checkBlocks() {
  const t = [1n];
  while (t.length < 4096) t.push(...t.map(x => -x));
  let cases = 0;
  for (const g of [[[-2,3n],[0,-5n],[1,4n]], [[-5,-2n],[-1,1n],[3,-4n],[7,3n]]]) {
    const bound = g.reduce((a,[j,x]) => a + BigInt(Math.abs(j))*(x < 0n ? -x : x), 0n);
    for (let D = 1; D <= 128; D *= 2) {
      let reference;
      for (let start = 0; start + D + 7 <= t.length; start += D) {
        let full = 0n, cut = 0n;
        for (let i = start; i < start + D; i++) {
          let a = 0n, b = 0n;
          for (const [j,x] of g) {
            a += (t[i-j] || 0n)*x;
            if (start <= i-j && i-j < start+D) b += t[i-j]*x;
          }
          full += a < 0n ? -a : a;
          cut += b < 0n ? -b : b;
        }
        if (!start) reference = cut;
        if (cut !== reference || full-cut > bound || cut-full > bound) throw Error("block");
        cases++;
      }
    }
  }
  return cases;
}

for (const h of [1,2,4,8,16]) partitions(h, 4096);
let cases = 0;
for (const q of [3n,5n,7n,9n,17n,31n]) cases += replacement(q, 48);
console.log("partition coefficients", 5*4096, "diagonal bounds", cases, "blocks", checkBlocks());
