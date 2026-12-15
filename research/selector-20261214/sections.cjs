"use strict";

// Real section operators on monomial coefficients. Integer inputs stay exact.
function sections(p) {
  const h = p.length;
  if (!h) throw RangeError("positive dimension required");
  const v = p.concat(Array(h).fill(0n));
  for (let round = 0; round < h; round++) {
    for (let j = h + round; j >= 1; j--) v[j] -= v[j-1];
  }
  return [0, 1].map(bit => p.map((_, j) => v[2*j + bit]));
}

// Result r is the section of residue r, low bits processed first.
function split(p, depth) {
  if (!Number.isSafeInteger(depth) || depth < 0) throw RangeError("depth");
  let rows = [p];
  for (let i = 0; i < depth; i++) {
    const next = Array(2 * rows.length);
    rows.forEach((row, j) => {
      [next[j], next[j + rows.length]] = sections(row);
    });
    rows = next;
  }
  return rows;
}

function multiply(p, q) {
  const out = Array(p.length + q.length - 1).fill(0n);
  p.forEach((x,i) => q.forEach((y,j) => { out[i+j] += x*y; }));
  return out;
}

// Numerator of the radial coefficient norm at a/b, denominator b^(length-1).
function radial(p, a, b) {
  if (b <= 0n || a < 0n || !p.length) throw RangeError("radius or length");
  let sum = 0n, power = 1n;
  for (const x of p) {
    sum = b * sum + power * (x < 0n ? -x : x);
    power *= a;
  }
  return sum;
}

module.exports = {sections, split, multiply, radial};
