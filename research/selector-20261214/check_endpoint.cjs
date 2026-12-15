"use strict";

const {norm, binaryPrefix, bounds} = require("./endpoint_bounds.cjs");

function multiply(p, q) {
  const out = Array(p.length + q.length - 1).fill(0n);
  for (let i = 0; i < p.length; i++) {
    for (let j = 0; j < q.length; j++) out[i+j] += p[i]*q[j];
  }
  return out;
}

// Compute both sections from an independent binomial convolution.
function sections(p) {
  const h = p.length;
  const factor = [1n];
  for (let i = 0; i < h; i++) {
    factor.push(-factor[i] * BigInt(h-i) / BigInt(i+1));
  }
  const image = multiply(p, factor);
  return [0,1].map(bit => image.filter((_, j) => j % 2 === bit));
}

function sectionNorm(p, k) {
  if (!k) return norm(p);
  const [even, odd] = sections(p);
  return sectionNorm(even, k-1) + sectionNorm(odd, k-1);
}

let checks = 0;
for (const h of [1, 2, 3, 4, 8, 16]) {
  const sums = [];
  const p = Array.from({length: h}, (_, i) => BigInt(i*i - 3*i + 1));
  for (let k = 0; k <= 9; k++) {
    const prefix = binaryPrefix(h, k);
    sums.push(norm(prefix));
    if (sectionNorm(p,k) !== norm(multiply(p,prefix))) throw Error("sections");
    for (let i = 0; i <= k; i++) {
      if (sums[k] > sums[i] * sums[k-i]) throw Error("upper inequality");
    }
    if (h === 1 && sums[k] !== 2n ** BigInt(k)) throw Error("unit exponent");
    checks++;
  }
}

let certificates = 0;
for (const [h, last] of [[1,8], [2,10], [3,4], [4,3]]) {
  const previous = [null];
  for (let k = 1; k <= last; k++) {
    const result = bounds(h, k);
    const {numerator, denominator, upper, witness} = result;
    if (numerator <= 0n || numerator > upper*denominator) throw Error("interval");
    if (sectionNorm(witness,k)*denominator !== norm(witness)*numerator) {
      throw Error("minimum witness");
    }
    for (let i = 1; i < k; i++) {
      const a = previous[i], b = previous[k-i];
      if (numerator*a.denominator*b.denominator < denominator*a.numerator*b.numerator) {
        throw Error("lower inequality");
      }
    }
    previous.push(result);
    certificates++;
  }
}
const sample = bounds(2,10);
if (sample.numerator !== 59304n || sample.denominator !== 1n || sample.upper !== 107216n) {
  throw Error("example");
}
console.log("section identities", checks, "finite certificates", certificates);
