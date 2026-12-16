"use strict";

// Enclose the periodic function at phases 0 and 1/2 in units of 2^(-64).
// Only the assertions on the integer endpoints are used for certification.
const unit = 1n << 64n;
const order = 256n;

function encloseF(p, q) {
  // Partial sum of 1/F(x) = 1 + x/2! + ... + x^order/(order+1)!.
  // Subsequent term ratios are below 1/2, so the remaining positive
  // tail is at most the last term retained.
  if (p <= 0n || p > 64n*q) throw Error("series range");
  let num = 1n, den = 1n;
  for (let k = order; k >= 1n; k--) {
    den *= q*(k+1n);
    num = den + p*num;
  }
  return [unit*den / (num + p**order), (unit*den + num - 1n) / num];
}

function phase(half) {
  let left = unit, right = unit;
  if (half) {
    left = 0n;
    while (right - left > 1n) {
      const m = (left+right)/2n;
      if (2n*m*m < unit*unit) left = m;
      else right = m;
    }
    if (2n*left*left > unit*unit || 2n*right*right < unit*unit) throw Error("root");
  }
  let lo = half ? -unit/2n : 0n, hi = lo;
  for (let j = -64; j <= 6; j++) {
    const mult = 1n << BigInt(Math.max(0, j));
    const den = unit << BigInt(Math.max(0, -j));
    const offset = j < 0 ? unit : 0n;
    // F is decreasing on positive arguments.
    lo += encloseF(mult*right, den)[0] - offset;
    hi += encloseF(mult*left, den)[1] - offset;
  }
  // j < -64: 0 <= 1-F(x) <= x. For j >= 7, F(x) <= 2x*2^(-x)
  // and the first x exceeds 64. Subsequent majorants at least halve.
  return [lo - 1n, hi + 256n];
}

const zero = phase(false), half = phase(true);
if ((zero[0]-half[1])*1000000n <= 27n*unit) throw Error("separation");
console.log("scaled intervals", zero.map(String), half.map(String));

// Independent coin-change counts and exact dyadic rectangle brackets.
function check(h, N) {
  const b = Array(N+1).fill(0n);
  b[0] = 1n;
  for (let u = 1; u <= N; u *= 2) {
    for (let color = 0; color < (u === 1 ? 2*h : h); color++) {
      for (let n = u; n <= N; n++) b[n] += b[n-u];
    }
  }
  const c = b.map((x,i) => i ? x - b[i-1] : x);
  let checks = 0;
  for (let n = 2; n <= N/2; n *= 2) {
    let sum = 0n;
    for (let u = 1; u <= n; u *= 2) {
      let rect = 0n;
      for (let i = n-u; i >= 0; i -= u) rect += c[i] * BigInt(u);
      if (rect > b[n-1] || rect < b[n]-BigInt(u)*c[n]) throw Error("rectangle");
      if (u >= 2 && rect > 2n*b[n-u/2]) throw Error("upper tail");
      sum += rect*BigInt(u === 1 ? 2*h-1 : h);
      checks++;
    }
    if (sum !== BigInt(n)*c[n]) throw Error("log derivative");
    if (h === 1) {
      const total = b.slice(0,n).reduce((s,x) => s+x);
      if (2n*total !== b[2*n-1]) throw Error("unit-color sum");
    }
  }
  return checks;
}
let checks = 0;
for (const h of [1,2,4,8]) checks += check(h, 32768);
console.log("dyadic brackets", checks);
