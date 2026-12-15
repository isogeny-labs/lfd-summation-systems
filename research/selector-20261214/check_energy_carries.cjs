"use strict";

const {binaryPrefix} = require("./endpoint_bounds.cjs");
const gcd = (a,b) => b ? gcd(b,a%b) : a;
const mod = (a,N) => (a%N+N)%N;
let cases = 0, residues = 0, corrections = 0, transitions = 0;

function checkMass(h,n,p,q) {
  const N = 2**n;
  const w = binaryPrefix(h,n).slice(0,N).map(x => x<0n ? -x : x);
  const sq = w.map(x => x*x);
  const direct = Array(N).fill(0n);
  for (let i=0; i<N; i++) for (let j=0; j<N; j++) {
    const product = w[i]*w[j];
    for (let k=0; k<N; k++) direct[mod(q*(i-j)-p*k,N)] += product*sq[k];
  }

  // Independently solve for i-j in the cyclic autocorrelation.
  const corr = w.map((_,d) => w.reduce((s,x,j) => s+x*w[(j+d)%N],0n));
  let inv = 1;
  while (inv<N && (q*inv)%N !== 1) inv++;
  if (inv===N) throw Error("inverse");
  for (let c=0; c<N; c++) {
    const mass = sq.reduce((s,x,k) => s+x*corr[inv*(p*k+c)%N],0n);
    if (mass !== direct[c]) throw Error("residue mass");
    residues++;
  }
  cases++;
}

function checkCarries(p,q) {
  const B = 2**7;
  const value = (i,j,k) => q*(i-j)-p*k;
  function witness(target) {
    for (let k=0; k<B; k++) {
      const d = (target+p*k)/q;
      if (Number.isInteger(d) && Math.abs(d)<B)
        return value(Math.max(d,0),Math.max(-d,0),k);
    }
    throw Error("missing correction");
  }
  for (let c=-q; c<=p+q; c++) {
    if (-q<c && c<p+q) {
      // Append to residue c, or prepend to a block of value -c times its base.
      if (B*c+witness(-B*c) !== 0 || witness(c)-c !== 0) throw Error("correction");
      corrections += 2;
    }
    for (let i=0; i<2; i++) for (let j=0; j<2; j++) for (let k=0; k<2; k++) {
      const prev = (c-value(i,j,k))/2;
      if (!Number.isInteger(prev)) continue;
      const lower = c===-q && i===1 && j===0 && k===0;
      const upper = c===p+q && i===0 && j===1 && k===1;
      if (lower || upper) {
        if (prev!==c) throw Error("endpoint loop");
      } else if (!(prev>-q && prev<p+q)) throw Error("boundary transition");
      transitions++;
    }
  }
}

for (let p=1; p<=8; p++) for (const q of [1,3,5,7,9]) {
  if (gcd(p,q)!==1) continue;
  checkCarries(p,q);
  for (const h of [2,4,6,8]) for (let n=1; n<=5; n++) checkMass(h,n,p,q);
}
console.log("zero residues",cases,"all residues",residues,
            "corrections",corrections,"transitions",transitions);
