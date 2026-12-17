"use strict";

const {binaryPrefix, norm} = require("./endpoint_bounds.cjs");
const {columns, cylinderRow, rawMass} = require("./cylinders.cjs");

function apply(matrix, column) {
  return column.map((_, i) => matrix.reduce((s,c,j) => s + c[i]*column[j], 0n));
}

// Newton identities from power traces. Return descending coefficients.
function characteristic(matrix) {
  const n = matrix.length, trace = [0n], p = [1n];
  let power = matrix;
  for (let k = 1; k <= n; k++) {
    trace.push(power.reduce((s,col,j) => s + col[j], 0n));
    let t = 0n;
    for (let j = 1; j <= k; j++) t -= trace[j]*p[k-j];
    if (t % BigInt(k)) throw Error("Newton division");
    p.push(t / BigInt(k));
    if (k !== n) power = power.map(col => apply(matrix, col));
  }
  return p;
}

function gcd(a, b) {
  while (b) [a,b] = [b,a%b];
  return a < 0n ? -a : a;
}

function schur(p) {
  while (p.length > 1) {
    const a = p[0], b = p[p.length-1];
    if (a*a <= b*b) throw Error("failed disk bound");
    const q = p.slice(0,-1).map((x,i) => a*x - b*p[p.length-1-i]);
    const g = q.reduce(gcd, 0n);
    p = q.map(x => x/g);
  }
}

// Two words with different spectral radii per letter. r=a/b.
function spectralCheck(h, a, b) {
  const [even, odd] = columns(h);
  const x = h === 2 ? -a : a;
  const p = characteristic(even);
  const value = p.reduce((s,c,i) => s*x + c*b**BigInt(i), 0n);
  if (value >= 0n || h % 2) throw Error("real-root bound");
  const product = odd.map(col => apply(even, col));
  const poly = characteristic(product);
  schur(poly.map((c,i) => c*a**BigInt(2*(h-i))*b**BigInt(2*i)));
}

let rows = 0, counts = 0;
for (const h of [1,2,3,4,5,8,16]) {
  const m = columns(h);
  // The coefficients below index 2^14 agree with those of B.
  const coeff = binaryPrefix(h,14);
  for (let i = 0; i < 45; i++) {
    const row = cylinderRow(m,i);
    for (let j = 0; j < h; j++) {
      if (row[j] !== (coeff[i-j] || 0n)) throw Error("functional");
      rows++;
    }
    for (let k = 0; k <= 8; k++) {
      const size = 2**k;
      const expected = norm(coeff.slice(i*size,(i+1)*size));
      if (expected !== rawMass(row,m,k)) throw Error("cylinder mass");
      counts++;
    }
  }
}
const tests = [[2,3n,2n],[4,5n,1n],[8,41n,1n],[16,3281n,1n]];
if (process.argv.includes("--extended")) tests.push([32,21523361n,1n]);
for (const args of tests) spectralCheck(...args);
console.log("row entries",rows,"cylinder masses",counts,"spectral gaps",tests.length);
