"use strict";

// Coefficients in increasing order. Only small h,k are practical.
function norm(p) {
  return p.reduce((s, x) => s + (x < 0n ? -x : x), 0n);
}

function gcd(a, b) {
  if (b < 0n) b = -b;
  while (b) [a, b] = [b, a % b];
  return a;
}

function binaryPrefix(h, k) {
  if (!Number.isSafeInteger(h) || h < 1 || !Number.isSafeInteger(k) || k < 0 ||
      h * (2 ** k - 1) >= 2 ** 32 - 1) throw RangeError("prefix size");
  const p = [1n];
  for (let j = 0; j < k; j++) {
    const step = 2 ** j;
    for (let r = 0; r < h; r++) {
      for (let i = p.length - 1; i >= 0; i--) {
        p[i+step] = (p[i+step] || 0n) - p[i];
      }
    }
  }
  return p;
}

function determinant(rows) {
  if (rows.length === 0) return 1n;
  const [first, ...rest] = rows;
  let sum = 0n;
  for (let j = 0; j < first.length; j++) {
    if (first[j]) {
      const minor = rest.map(row => row.filter((_, col) => col !== j));
      sum += (j % 2 ? -1n : 1n) * first[j] * determinant(minor);
    }
  }
  return sum;
}

// On each face of the real l1 sphere cut by coefficient sign planes,
// the norm is linear. A minimum occurs on one of the resulting rays.
function bounds(h, k) {
  if (k < 1) throw RangeError("positive k required");
  const prefix = binaryPrefix(h, k);
  const upper = norm(prefix);
  const output = Array.from({length: prefix.length + h - 1}, (_, i) =>
    Array.from({length: h}, (_, j) => prefix[i-j] || 0n));
  const input = Array.from({length: h}, (_, i) =>
    Array.from({length: h}, (_, j) => BigInt(i === j)));
  const unique = new Map();
  for (const row of [...input, ...output]) {
    const factor = row.reduce(gcd, 0n);
    if (!factor) continue;
    const sign = row.find(x => x !== 0n) < 0n ? -1n : 1n;
    const normal = row.map(x => sign * x / factor);
    unique.set(normal.join(), normal);
  }
  let numerator = upper, denominator = 1n, witness = input[0];
  const normals = [...unique.values()];
  function visit(start, chosen) {
    if (chosen.length === h - 1) {
      const p = input.map((_, j) => (j % 2 ? -1n : 1n) *
        determinant(chosen.map(row => row.filter((_, col) => col !== j))));
      const size = norm(p);
      if (!size) return;
      const image = norm(output.map(row => row.reduce((a,x,i) => a + x*p[i], 0n)));
      if (image * denominator < numerator * size) {
        const factor = gcd(image, size);
        numerator = image / factor;
        denominator = size / factor;
        witness = p;
      }
      return;
    }
    for (let j = start; j <= normals.length - (h-1-chosen.length); j++) {
      visit(j+1, [...chosen, normals[j]]);
    }
  }
  visit(0, []);
  return {numerator, denominator, upper, witness};
}

module.exports = {norm, binaryPrefix, bounds};
