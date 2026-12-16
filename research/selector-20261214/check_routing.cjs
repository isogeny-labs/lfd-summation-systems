"use strict";

const {columns, cylinderRow} = require("./cylinders.cjs");
const gcd = (a,b) => b ? gcd(b,a%b) : a;

// A full set of pivots modulo 65537 certifies full rank over Q.
function independent(pivots, row) {
  let v = row.map(x => x % 65537n);
  for (let i=0; i<v.length; i++) {
    if (!v[i]) continue;
    const w = pivots[i];
    if (!w) {
      pivots[i] = v;
      return true;
    }
    v = v.map((x,k) => (w[i]*x-v[i]*w[k]) % 65537n);
  }
  return false;
}

let bases = 0, routes = 0, samples = 0, largest = 0;
function checkRoute(p,q,a,j,m) {
  const D = 2**(j.toString(2).length-1);
  let R = 2*D;
  while (m >= R) R *= 2;
  const i = Math.max(R/2,m), l = i-m;
  if (i >= R || i < R/2 || l < 0 || l >= R/2) throw Error("opposite halves");

  // U,V,X below are numerators in quarters. Use a common grid of 4R
  // for u, v and 1+t, then subtract p/q from (R/D)(u-v)/(1+t).
  const scale = BigInt(R/D), P = BigInt(p), Q = BigInt(q);
  for (let U=0n; U<4n; U++) for (let V=0n; V<4n; V++) for (let X=0n; X<4n; X++) {
    const u = BigInt(4*i)+U, v = BigInt(4*l)+V;
    const J = BigInt(4*j)+X, t = BigInt(4*(j-D))*scale+X*scale;
    const den = BigInt(4*R)+t;
    const residual = Q*(U-V)-P*X-BigInt(4*a);
    if ((Q*scale*(u-v)-P*den)*J !== residual*den) throw Error("routing");
    samples++;
  }
  routes++;
  largest = Math.max(largest,j);
}

for (const h of [2,4,6,8]) {
  const A = columns(h);
  for (const q of [1,3,5,7,9]) for (let p=1; p<=8; p++) {
    if (gcd(p,q) !== 1) continue;
    for (let a=-p-q-1; a<=q+1; a++) {
      const pivots = [];
      let rank = 0;
      for (let j=3; j<=1024 && rank<h; j++) {
        if ((p*j-a)%q || p*j-a < q) continue;
        if (!independent(pivots,cylinderRow(A,j))) continue;
        checkRoute(p,q,a,j,(p*j-a)/q);
        rank++;
      }
      if (rank !== h) throw Error("missing basis");
      bases++;
    }
  }
}
console.log("bases",bases,"routes",routes,"samples",samples,"largest j",largest);
