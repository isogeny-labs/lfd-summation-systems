"use strict";

const {binaryPrefix} = require("./endpoint_bounds.cjs");
let digits = 0, bins = 0, gaps = 0;

function checkCarry(B,n) {
  const N = B**n;
  // The unseen tail can borrow either zero or one from the prefix.
  for (let u=0; u<N; u++) for (let v=0; v<N; v++) for (const b of [0,1]) {
    const s = (u-v-b+N)%N;
    for (let t=1; t<N; t*=B) {
      const diff = Math.floor(u/t)-Math.floor(v/t)-Math.floor(s/t);
      if ((diff+N)%B > 1) throw Error("borrow");
      digits++;
    }
  }
}

// Unnormalized iid digit weights. Both sides omit (sum p)^(2n).
function checkMass(p,n) {
  const B = p.length, N = B**n;
  const w = p.map((_,s) => p.reduce((a,x,i) => a+x*p[(i-s+B)%B],0n));
  let mass = [1n];
  for (let j=0; j<n; j++) mass = mass.flatMap(t => p.map(x => x*t));
  const direct = Array(N).fill(0n);
  for (let u=0; u<N; u++) for (let v=0; v<N; v++)
    direct[(u-v+N)%N] += mass[u]*mass[v];
  for (let s=0; s<N; s++) {
    let bound = 1n;
    for (let t=1; t<N; t*=B) {
      const i = Math.floor(s/t)%B;
      bound *= w[i]+w[(i+1)%B];
    }
    // Even counting both possible final borrows, each pair occurs at most once.
    if (direct[s]+direct[(s+1)%N] > bound) throw Error("carry domination");
    bins++;
  }
}

// Gaps of distinct projected points are (a-sqrt(2)b)/N. The integer
// norm is nonzero and |a+sqrt(2)b| < 3N, so the gap exceeds 1/(3N²).
function checkGaps(N) {
  for (let a=1-N; a<N; a++) for (let b=1-N; b<N; b++) {
    if (!a && !b) continue;
    const norm = Math.abs(a*a-2*b*b), room = 3*N-Math.abs(a);
    if (norm < 1 || room*room <= 2*b*b) throw Error("quadratic separation");
    gaps++;
  }
}

for (let L=1; L<=4; L++) for (let n=2; L*n<=8; n++) {
  const B = 2**L;
  checkCarry(B,n);
  for (const h of [2,3,4,6,8])
    checkMass(binaryPrefix(h,L).slice(0,B).map(x => x<0n ? -x : x),n);
}
for (let r=2; r<=8; r++) checkGaps(2**r);
console.log("digit checks",digits,"mass bounds",bins,"quadratic gaps",gaps);
