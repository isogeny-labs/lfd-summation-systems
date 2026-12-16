"use strict";

const gcd = (a,b) => b ? gcd(b,a%b) : a;
let cases = 0, boxes = 0, edges = 0, strip = 0;
const peak = [0,0];

function check(n,p,q) {
  const N = 2**n, Q = 2*N*q, P = 2*N*p;
  // Q(u-v)-Px = T. On the unit cube the range is [-Q-P,Q].
  const hits = new Uint8Array(N**3);
  function visit(size,i,j,k,T,mask) {
    if (T < -Q-P || T > Q) return;
    if (size === N) {
      hits[(i*N+j)*N+k] |= mask;
      return;
    }
    for (let u=0; u<2; u++) for (let v=0; v<2; v++) for (let x=0; x<2; x++)
      visit(2*size,2*i+u,2*j+v,2*k+x,2*T-Q*(u-v)+P*x,mask);
  }

  // All intercept breakpoints and a midpoint between consecutive grid
  // levels. Shift by +/-1/N for the strip and include exterior misses.
  const shift = 2*q;
  for (let T=-Q-P-shift-1; T<=Q+shift+1; T++) {
    hits.fill(0);
    visit(1,0,0,0,T,1);
    visit(1,0,0,0,T-shift,2);
    visit(1,0,0,0,T+shift,4);
    const left = new Uint8Array(N*N), right = new Uint8Array(N*N);
    for (let i=0; i<N; i++) for (let j=0; j<N; j++) for (let k=0; k<N; k++) {
      // Independent extrema at opposite corners of the closed box.
      const lo = Q*(i-j-1)-P*(k+1), hi = Q*(i-j+1)-P*k;
      const direct = lo <= N*T && N*T <= hi;
      const near = lo-Q <= N*T && N*T <= hi+Q;
      const mask = hits[(i*N+j)*N+k];
      if (Boolean(mask&1) !== direct) throw Error("child intercept");
      if (Boolean(mask) !== near) throw Error("strip cover");
      boxes++;
      if (near) strip++;
      if (!direct) continue;
      const degree = Math.max(++left[i*N+k],++right[j*N+k]);
      const endpoint = Number(p === 2*q);
      if (degree > 4+endpoint) throw Error("closed degree");
      peak[endpoint] = Math.max(peak[endpoint],degree);
      edges++;
    }
    // At slope 2 the two corner contacts give five neighbors, j=1,...,5.
    if (N===8 && p===2*q && T===0 && left[4*N]!==5) throw Error("endpoint");
    cases++;
  }
}

for (let q=1; q<=6; q++) for (let p=q; p<=2*q; p++) {
  if (gcd(p,q)!==1) continue;
  for (let n=1; n<=4; n++) check(n,p,q);
}
if (peak[0]!==4 || peak[1]!==5) throw Error("sharp degrees");
console.log("intercepts",cases,"boxes",boxes,"edges",edges,"strip boxes",strip,
            "peak degrees",...peak);
