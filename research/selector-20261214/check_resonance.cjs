"use strict";

const {binaryPrefix} = require("./endpoint_bounds.cjs");
const sign = a => a > 0n ? 1 : a < 0n ? -1 : 0;

// Sign of a + b sqrt(2). For opposite signs compare squared magnitudes.
function quadratic(a,b) {
  if (a*b >= 0n) return sign(a || b);
  return sign(a)*sign(a*a - 2n*b*b);
}

// Sign of A + B sqrt(2+sqrt(2)), A=a+b sqrt(2), B=c+d sqrt(2).
function quartic([a,b,c,d]) {
  const u = quadratic(a,b), v = quadratic(c,d);
  if (u*v >= 0) return u || v;
  const r = c*c + 2n*d*d, s = 2n*c*d;
  return u*quadratic(a*a + 2n*b*b - 2n*r - 2n*s, 2n*a*b - r - 2n*s);
}

// Twice the centered sum in the above basis. Squared coefficients
// are symmetric, so imaginary parts cancel. Fold phases onto [0,pi/2].
function twiceSum(p,m,k) {
  const D = p.length-1, w = Array(5).fill(0n);
  for (let i=0; i<=D; i++) {
    if (p[i]**2n !== p[D-i]**2n) throw Error("symmetry");
    const j = Math.abs((2*i-D)*k*8 / 2**m) % 16;
    if (!Number.isInteger(j)) throw Error("phase outside sixteenth roots");
    const t = Math.min(j,16-j);
    w[Math.min(t,8-t)] += (t > 4 ? -1n : 1n)*p[i]**2n;
  }
  // 2 cos(3 pi/8) = (sqrt(2)-1) sqrt(2+sqrt(2)).
  return [2n*w[0],w[2],w[1]-w[3],w[3]];
}

let count = 0;
for (const h of [2,4,6,8]) for (let N=1; N<=10; N++) {
  const p = binaryPrefix(h,N);
  for (let m=1; m<=Math.min(N,4); m++) for (let k=0; k<2**m; k++) {
    if (quartic(twiceSum(p,m,k)) !== 1) throw Error("nonpositive centered sum");
    count++;
  }
}
const odd = twiceSum(binaryPrefix(3,2),2,1);
if (odd.join() !== "0,-36,0,0" || quartic(odd) !== -1) throw Error("odd example");
console.log("positive centered sums",count,"odd example -18 sqrt(2)");
