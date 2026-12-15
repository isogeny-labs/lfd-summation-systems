"use strict";

const gcd = (a,b) => b ? gcd(b,a%b) : a;
const add = (m,c,w) => m.set(c,(m.get(c) || 0n)+w);
let graphs = 0, joins = 0, loops = 0, cases = 0, bins = 0, exits = 0;

// Positive unnormalized digit weights (1,2), (1,3), (1,5)^2.
function weights(n,b) {
  let w = [1n];
  for (let i=0; i<n; i++) w = w.flatMap(x => [x,b*x]);
  return w;
}

function check(p,q) {
  const lo = -q, hi = p+q, margin = 5;
  const interior = c => lo<c && c<hi;
  const digits = [];
  for (let i=0; i<2; i++) for (let j=0; j<2; j++) for (let k=0; k<2; k++)
    digits.push({id:4*i+2*j+k,t:q*(i-j)-p*k,w:BigInt((1+i)*(1+2*j)*(1+4*k)**2)});

  // Every ordered pair can be joined in exactly 14 interior steps via
  // zero. Track the forward and backward sets for exactly seven steps.
  let from = new Set([0]), to = new Set([0]);
  for (let n=0; n<7; n++) {
    const f = new Set(), b = new Set();
    for (let c=lo+1; c<hi; c++) for (const {t} of digits) {
      const d = 2*c+t;
      if (interior(d) && from.has(c)) f.add(d);
      if (to.has(d)) b.add(c);
    }
    from = f; to = b;
  }
  if (from.size!==hi-lo-1 || to.size!==hi-lo-1) throw Error("interior connectivity");
  joins += from.size*to.size;
  graphs++;

  // At an endpoint exactly one digit stays. Beyond it the distance
  // at least doubles, so trimming outside the enlarged window is safe.
  for (const e of [lo,hi]) {
    const stay = digits.filter(({t}) => 2*e+t===e);
    if (stay.length!==1 || stay[0].id!==(e===lo ? 4 : 3)) throw Error("loop");
    for (let r=0; r<=margin; r++) for (const {t} of digits) {
      const sign = e===lo ? -1 : 1;
      if (sign*(2*(e+sign*r)+t-e)<2*r) throw Error("return");
    }
    loops++;
  }

  const states = Array.from({length:hi-lo+1},(_,i) => i+lo);
  let transfer = states.map(c => new Map([[c,1n]]));
  const witnessed = new Set();
  for (let n=1; n<=5; n++) {
    const B = 2**n, u = weights(n,2n), v = weights(n,3n), x = weights(n,25n);
    const direct = new Map();
    for (let i=0; i<B; i++) for (let j=0; j<B; j++) for (let k=0; k<B; k++)
      add(direct,q*(i-j)-p*k,u[i]*v[j]*x[k]);
    transfer = transfer.map((prev,index) => {
      const next = new Map(), start = states[index];
      for (const [c,mass] of prev) for (const {t,w} of digits) {
        const d = 2*c+t;
        if (lo-margin<=d && d<=hi+margin) add(next,d,mass*w);
      }
      for (let d=lo-margin; d<=hi+margin; d++) {
        const observed = next.get(d) || 0n;
        if (observed!==(direct.get(d-B*start) || 0n)) throw Error("terminal mass");
        bins++;
        if (observed && interior(start) && !interior(d)) {
          exits++;
          witnessed.add(d<lo ? "below" : d>hi ? "above" : d);
        }
      }
      cases++;
      return next;
    });
  }
  if (witnessed.size!==4) throw Error("untested exit");
}

for (let p=1; p<=8; p++) for (const q of [1,3,5,7,9])
  if (gcd(p,q)===1) check(p,q);
console.log("graphs",graphs,"joins",joins,"loops",loops,
            "terminal laws",cases,"bins",bins,"exit bins",exits);
