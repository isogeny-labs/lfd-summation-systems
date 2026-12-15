"use strict";

const {binaryPrefix, norm} = require("./endpoint_bounds.cjs");
const {sections, split, multiply, radial} = require("./sections.cjs");

function choose(n, k) {
  let c = 1n;
  for (let j = 1; j <= k; j++) c = c * BigInt(n+1-j) / BigInt(j);
  return c;
}

function jet(p, i) {
  let c = 0n;
  for (let j = i; j < p.length; j++) c += choose(j, i) * p[j];
  return c;
}

// Verify A1 p = -z^(-1/2) A0 p in the truncated expansion at 1.
let jets = 0, checks = 0, edges = 0;
for (let h = 1; h <= 16; h++) {
  for (let i = 0; i < h; i++) {
    const basis = Array.from({length: h}, (_, j) => BigInt(i === j));
    const [even, odd] = sections(basis);
    for (let k = 0; k < h; k++) {
      let c = jet(odd, k) * 4n ** BigInt(k);
      for (let j = 0; j <= k; j++) {
        c += (-1n) ** BigInt(j) * choose(2*j,j) * 4n ** BigInt(k-j) * jet(even,k-j);
      }
      if (c) throw Error("jet identity");
      jets++;
    }
  }
}

for (const h of [1, 2, 3, 4, 5, 8]) {
  const p = Array.from({length: h}, (_, i) => BigInt(1 - 3*i + i*i));
  const g = Array.from({length: h+6}, (_, i) => BigInt(i + 1));
  let edge = null;
  for (let k = 0; k <= 7; k++) {
    const D = 2 ** k, prefix = binaryPrefix(h, k);
    const expected = multiply(p, prefix);
    const rows = split(p, k);
    if (expected.length !== D*h) throw Error("length");
    for (let r = 0; r < D; r++) {
      if (!rows[r].every((v, j) => v === expected[D*j+r])) throw Error("residue");
    }
    // Keep two further levels in the terminal factor to detect overlaps.
    const tail = binaryPrefix(h, 2);
    const full = multiply(p, binaryPrefix(h, k+2));
    for (const [a,b] of [[1n,1n], [3n,4n], [7n,8n]]) {
      let sum = 0n;
      for (let r = 0; r < D; r++) {
        const value = radial(multiply(rows[r], tail), a ** BigInt(D), b ** BigInt(D));
        sum += a ** BigInt(r) * b ** BigInt(D-1-r) * value;
      }
      if (sum !== radial(full, a, b)) throw Error("radial identity");
      checks++;
    }
    if (D > g.length) {
      const current = norm(multiply(g, prefix).slice(h*D));
      if (edge !== null && current !== edge) throw Error("unstable upper edge");
      edge = current;
      edges++;
    }
  }
}
console.log("jet coefficients", jets, "radial identities", checks, "edge norms", edges);
