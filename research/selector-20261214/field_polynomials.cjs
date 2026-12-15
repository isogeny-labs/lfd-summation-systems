"use strict";

const {affineLaws} = require("./stage_histogram.cjs");

function valuation(x) {
  let a = 0;
  while (!(x & 1n)) {
    x >>= 1n;
    a++;
  }
  return a;
}

function type(q) {
  if (typeof q !== "bigint" || q < 3n || !(q & 1n)) throw RangeError("odd field");
  return [valuation(q - 1n), valuation(q + 1n)].join(",");
}

function gcd(a, b) {
  if (b < 0n) b = -b;
  while (b) [a, b] = [b, a % b];
  return a;
}

// Multiply a low-degree-first coefficient array by X-x.
function extend(p, x) {
  const result = Array(p.length + 1).fill(0n);
  for (let j = 0; j < p.length; j++) {
    result[j] -= x * p[j];
    result[j+1] += p[j];
  }
  return result;
}

// A member of the stratum supplies d+1 distinct members via odd powers.
// Store one positive common denominator per tuple. No floating point fit.
function lawPolynomials(q, d, s) {
  const stratum = type(q);
  const samples = [affineLaws(q, d, s)], nodes = [q];
  let common = 1n;
  for (let i = 1; i <= d; i++) {
    const x = nodes[i-1] * q * q;
    for (const y of nodes) common *= x - y;
    nodes.push(x);
    samples.push(affineLaws(x, d, s));
  }
  const polynomials = new Map();
  for (let i = 0; i <= d; i++) {
    let top = [1n], bottom = 1n;
    for (let j = 0; j <= d; j++) {
      if (i === j) continue;
      top = extend(top, nodes[j]);
      bottom *= nodes[i] - nodes[j];
    }
    const scale = common / bottom;
    for (const [key, value] of samples[i]) {
      if (!polynomials.has(key)) {
        polynomials.set(key, {num: Array(d+1).fill(0n), den: common});
      }
      const p = polynomials.get(key);
      for (let j = 0; j <= d; j++) p.num[j] += value * scale * top[j];
    }
  }
  for (const p of polynomials.values()) {
    const factor = p.num.reduce(gcd, common);
    p.den /= factor;
    p.num = p.num.map(c => c / factor);
  }
  return {stratum, d, s, polynomials};
}

function evaluate(model, q) {
  if (type(q) !== model.stratum) throw RangeError("valuation mismatch");
  const counts = new Map();
  for (const [key, {num, den}] of model.polynomials) {
    const value = num.reduceRight((a, x) => a * q + x, 0n);
    if (value < 0n || value % den) throw Error("invalid count");
    if (value) counts.set(key, value / den);
  }
  return counts;
}

function delay(r) {
  return r <= 2 ? 1 : (r - 1).toString(2).length;
}

function intercept(r, s) {
  const rank = BigInt(r);
  let beta = 1n - (BigInt(s) + 1n) * rank;
  for (let cap = 2n; cap < rank; cap *= 2n) beta -= rank - cap;
  return beta;
}

// Return the key with leading coefficient 1 and all nonzero coefficients
// of X^(d-1), including the balancing term in the leading cell.
function firstCorrection(q, d, s) {
  type(q);
  if (!Number.isSafeInteger(d) || d < 1 || !Number.isSafeInteger(s) ||
      s < (d === 1 ? 0 : delay(d)) || s + 2 * d >= Number.MAX_SAFE_INTEGER) {
    throw RangeError("parameters");
  }
  const a = valuation(q - 1n), b = valuation(q + 1n);
  const k = s + delay(d);
  const leading = [k, k, d, intercept(d, s), 0, 0].join(",");
  const corrections = new Map();
  let total = 0n;
  function add(tuple, count) {
    const key = tuple.join(",");
    corrections.set(key, (corrections.get(key) || 0n) + count);
    total += count;
  }
  if (d <= 2) {
    for (let v = 0; v <= a; v++) {
      const t = Math.max(s + 1, v);
      const phi = 1n << BigInt(Math.max(0, v - 1));
      if (d === 1) add([t, t, 1, -BigInt(s + 1), 1, 1], phi);
      else add([k, t, 2, intercept(2, s), 0, 1], phi);
    }
  }
  if (d >= 2) {
    for (let tau = 1; tau <= Math.max(a, b); tau++) {
      const first = tau <= s + 1 ? s + delay(d - 1) : tau - 1 + delay(d);
      const beta = intercept(d - 1, s) + BigInt(Math.max(0, tau - s - 1));
      const count = (1n << BigInt(tau - 1)) * BigInt(+(tau <= a) + +(tau <= b)) / 2n;
      add([first, first, d - 1, beta, 0, 0], count);
    }
  }
  corrections.set(leading, -total);
  return {leading, corrections};
}

module.exports = {lawPolynomials, evaluate, firstCorrection};
