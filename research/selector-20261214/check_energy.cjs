"use strict";

const {columns, descend} = require("./cylinders.cjs");
const {binaryPrefix} = require("./endpoint_bounds.cjs");

// Twice the positive quadratic form at h=2, as a+b sqrt(17).
function twiceR([x,y]) {
  return [2n*x*x + 5n*x*y + 2n*y*y, -x*y];
}

const matrices = columns(2);
let rows = 0;
function checkRow(v, depth) {
  const [a,b] = twiceR(v);
  // Compare with zero in the real embedding with positive sqrt(17).
  if (b >= 0n ? a <= 0n && a*a >= 17n*b*b : a <= 0n || a*a <= 17n*b*b) throw Error("positive form");
  const children = matrices.map(m => descend(v, m));
  const [c,d] = twiceR(children[0]), [e,f] = twiceR(children[1]);
  if (c+e !== a+17n*b || d+f !== a+b) throw Error("quadratic transfer");
  rows++;
  if (depth) children.forEach(w => checkRow(w, depth-1));
}
for (let x = -5; x <= 5; x++) checkRow([BigInt(x), 1n], 9);

// Check a finite analogue of the progression decomposition. With
// N a power of two, a primitive Nth root satisfies X^(N/2) = -1.
// Accumulate the entire group-ring vectors before this reduction.
function checkProgressions(a, m) {
  const N = a.length;
  const corr = Array(N).fill(0n);
  for (let i = 0; i < N; i++) {
    for (let j = 0; j < N; j++) corr[(i-j+N)%N] += a[i]*a[j];
  }
  for (let r = 0; r < m; r++) {
    const diff = Array(N).fill(0n);
    for (let k = r; k < N; k += m) {
      for (let t = 0; t < N; t++) diff[(k*t)%N] += corr[t];
    }
    for (let t = 0; t < N; t += N/m) diff[(r*t)%N] -= BigInt(N/m)*corr[t];
    for (let i = 0; i < N/2; i++) {
      if (diff[i] !== diff[i+N/2]) throw Error("residue projection");
    }
  }
}

let classes = 0;
for (const h of [1,2,3,4,5,8,16]) {
  const p = binaryPrefix(h, 8);
  for (let N = 16; N <= 256; N *= 2) {
    const a = p.slice(0,N).map(x => x < 0n ? -x : x);
    for (const m of [2,4,8,16]) {
      checkProgressions(a,m);
      classes += m;
    }
  }
}
console.log("quadratic rows",rows,"finite Fourier classes",classes);
