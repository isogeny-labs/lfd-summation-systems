"use strict";

// Exact finite Fourier sums, represented before evaluation at a root
// of unity by their nonnegative coefficients modulo X^modulus - 1.
const {descend} = require("./cylinders.cjs");

function residues(row, matrices, depth, modulus, multiplier) {
  if (!Number.isSafeInteger(depth) || depth < 0 ||
      !Number.isSafeInteger(modulus) || modulus < 1 ||
      typeof multiplier !== "bigint") throw RangeError("phase parameters");
  const m = BigInt(modulus);
  const shifts = [];
  let shift = (multiplier % m + m) % m;
  for (let i = 0; i < depth; i++) {
    shifts.push(Number(shift));
    shift = (2n * shift) % m;
  }
  function visit(v, k) {
    if (k === 0) {
      const base = Array(modulus).fill(0n);
      base[0] = v[0] < 0n ? -v[0] : v[0];
      return base;
    }
    const left = visit(descend(v, matrices[0]), k-1);
    const right = visit(descend(v, matrices[1]), k-1);
    const offset = shifts[k-1];
    for (let j = 0; j < modulus; j++) left[(j+offset) % modulus] += right[j];
    return left;
  }
  return visit(row, depth);
}

module.exports = {residues};
