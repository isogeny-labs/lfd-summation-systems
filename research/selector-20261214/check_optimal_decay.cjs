"use strict";

// Finite digit model. U,V use independent binary digits with weights
// (1,2). X is a difference of two independent (1,3) digit strings,
// independent also of U,V. Each difference has nonnegative transform.
// At depth n all masses below omit the common denominator 144^n.
const gcd = (a,b) => b ? gcd(b,a%b) : a;
let tents = 0, products = 0, splits = 0;

function difference(n,b) {
  let w = [1n];
  for (let k=0; k<n; k++) w = w.flatMap(x => [x,b*x]);
  const z = w.length-1, d = Array(2*z+1).fill(0n);
  w.forEach((x,i) => w.forEach((y,j) => { d[z+i-j] += x*y; }));
  return d;
}

function law(n,p,q) {
  const N = 2**n, z = (p+q)*(N-1);
  const w = Array(2*z+1).fill(0n), d = difference(n,2n), x = difference(n,3n);
  // w[z+t] is the weight at N(q(U-V)-pX)=t.
  d.forEach((a,i) => x.forEach((b,j) => {
    w[z+q*(i-N+1)-p*(j-N+1)] += a*b;
  }));
  const sums = [0n];
  for (const a of w) sums.push(sums.at(-1)+a);
  if (sums.at(-1)!==144n**BigInt(n)) throw Error("total mass");
  const at = i => sums[Math.max(0,Math.min(w.length,i+z))];
  const window = (t,r=q) => at(t+r+1)-at(t-r);
  // An extremal closed interval may be moved to an integer endpoint.
  let peak = 0n;
  for (let t=-z; t<=z; t++) if (window(t)>peak) peak=window(t);
  return {N,z,w,window,peak};
}

function checkTent({N,z,w,peak},q) {
  if (4*q>N) return;
  const circle = Array(N).fill(0n);
  w.forEach((a,i) => { circle[((i-z)%N+N)%N] += a; });
  function tent(t) {
    let sum = 0n;
    for (let j=-2*q; j<=2*q; j++)
      sum += BigInt(2*q-Math.abs(j))*circle[(N+t+j)%N];
    return sum;
  }
  const top = tent(0);
  let center = 0n;
  for (let t=0; t<N; t++) {
    const value = tent(t);
    let ball = 0n;
    for (let j=-q; j<=q; j++) ball += circle[(N+t+j)%N];
    if (BigInt(q)*ball>value || value>top) throw Error("translated tent");
    if (Math.min(t,N-t)<=2*q) center += circle[t];
    tents++;
  }
  if (BigInt(q)*peak>top || top>BigInt(2*q)*center) throw Error("centered bound");
}

function checkSplit(prefix,tail,full,q) {
  const M = tail.N, radius = tail.z+q;
  // At a fine center t the only possible prefix indices i satisfy
  // |t-Mi| <= radius <= 3qM. Three radius-q windows cover this range
  // after rescaling. Each conditional tail costs at most tail.peak.
  if (radius>3*q*M) throw Error("radius");
  for (let t=-full.z; t<=full.z; t++) {
    const low = Math.max(-prefix.z,Math.ceil((t-radius)/M));
    const high = Math.min(prefix.z,Math.floor((t+radius)/M));
    let sum = 0n, possible = 0n;
    for (let i=low; i<=high; i++) {
      const a = prefix.w[prefix.z+i];
      sum += a*tail.window(t-M*i);
      possible += a;
    }
    const first = Math.floor(t/M)-2*q;
    const cover = prefix.window(first)+prefix.window(first+2*q)+prefix.window(first+4*q);
    if (sum!==full.window(t) || sum>possible*tail.peak ||
        possible>cover || cover>3n*prefix.peak) throw Error("two-block bound");
    products++;
  }
  if (full.peak>3n*prefix.peak*tail.peak) throw Error("peak product");
  splits++;
}

for (let q=1; q<=5; q++) for (let p=q; p<=2*q; p++) {
  if (gcd(p,q)!==1) continue;
  const laws = [null];
  for (let n=1; n<=8; n++) {
    const full = law(n,p,q);
    laws.push(full);
    checkTent(full,q);
    for (let j=1; j<n; j++) checkSplit(laws[j],laws[n-j],full,q);
  }
}
console.log("translated tents",tents,"conditional windows",products,"peak products",splits);
