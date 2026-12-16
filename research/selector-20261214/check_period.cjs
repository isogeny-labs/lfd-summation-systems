"use strict";

const {residues} = require("./phase_residues.cjs");
const {columns, cylinderRow} = require("./cylinders.cjs");
const {binaryPrefix} = require("./endpoint_bounds.cjs");

let cases = 0, collisions = 0;
for (const h of [1,2,3,4,5,8,16]) {
  const matrix = columns(h);
  const coeff = binaryPrefix(h,10);
  for (let i = 0; i < 8; i++) {
    const row = cylinderRow(matrix, i);
    for (let depth = 0; depth <= 7; depth++) {
      const size = 2 ** depth;
      for (const m of [3,5,7,8,11,12,13,15,17]) {
        for (const a of [1n,2n,8n,512n,-3n]) {
          const expected = Array(m).fill(0n);
          for (let j = 0; j < size; j++) {
            const c = coeff[size*i+j];
            const r = (j*Number(a) % m + m) % m;
            expected[r] += c < 0n ? -c : c;
          }
          const actual = residues(row, matrix, depth, m, a);
          if (actual.some((v,j) => v !== expected[j])) throw Error("phase recursion");
          // Multiplication by a sufficiently high power of two annihilates
          // all residues when the modulus is itself dyadic.
          if (m === 8 && a % 8n === 0n) {
            if (actual.slice(1).some(Boolean)) throw Error("dyadic exception");
            collisions++;
          }
          cases++;
        }
      }
    }
  }
}
console.log("residue vectors", cases, "dyadic exceptions", collisions);
