"use strict";

// Unnormalized integer masses on Z/N. All probability denominators
// cancel in the tent test and are restored in the flattening bound.
const total = a => a.reduce((s,x) => s+x,0n);
const peak = a => a.reduce((s,x) => x>s ? x : s,0n);
const dot = (a,b) => a.reduce((s,x,i) => s+x*b[i],0n);
const reverse = a => a.map((_,i) => a[(a.length-i)%a.length]);
const conv = (a,b) => a.map((_,i) =>
  a.reduce((s,x,j) => s+x*b[(i-j+a.length)%a.length],0n));
const diff = a => conv(a,reverse(a));
function power(a,n) {
  if (n===1) return a;
  const half = power(a,Math.floor(n/2));
  const square = conv(half,half);
  return n%2 ? conv(a,square) : square;
}

let tents = 0, characters = 0, blocks = 0, examples = 0;
function checkTents(a,y) {
  const N = a.length, w = diff(a), z = diff(y);
  for (let r=1; r<=N/2; r++) {
    const tent = w.map((_,i) => BigInt(Math.max(0,r-Math.min(i,N-i))));
    const f = conv(w,tent);
    // The periodic tent is the autocorrelation of an interval.
    const alt = diff(conv(a,w.map((_,i) => BigInt(i<r))));
    if (f.some((x,i) => x!==alt[i])) throw Error("tent identity");
    for (let l=1; l<=5; l++) {
      const sum = power(z,l), p = BigInt(2*l);
      if (total(sum)!==total(y)**p) throw Error("convolution mass");
      if (dot(f,y)**p > f[0]**(p-1n)*dot(f,sum)) throw Error("positive definite");
      tents++;
    }
  }
}

// Suppose the last L digits (residue mod M=2^L) have max mass <=3/4.
// A character of order >=M separates any two different such residues.
// For each separated pair, 1-cos(2 pi k(i-j)/N) >= 8/N^2 by the
// sine chord bound. This yields a rational upper bound for |yhat(k)|^2.
function checkBlock(y,M) {
  const N = y.length, S = total(y), z = diff(y);
  const low = Array(M).fill(0n);
  y.forEach((x,i) => { low[i%M] += x; });
  if (4n*peak(low)>3n*S) return;
  let count = 0;
  for (let k=0; k<N; k++) {
    if (k*(M/2)%N===0) continue; // character order < M
    const separated = z.reduce((s,x,i) => s+((k*i)%N ? x : 0n),0n);
    if (separated < S*S-dot(low,low) || 4n*separated<S*S)
      throw Error("character separation");
    count++;
    characters++;
  }
  if (count!==N-M/2) throw Error("conductor count");

  // For l independent differences the Fourier inversion majorant
  // for N times the peak is M/2 + (N-M/2)(1-2/N^2)^l.
  const B = BigInt(N*N), C = BigInt(count);
  let l=1, num=B-2n, den=B;
  while (C*num>den) { l++; num*=B-2n; den*=B; }
  const sum = power(z,l), mass = total(sum);
  if (BigInt(N)*peak(sum)*den > (BigInt(M/2)*den+C*num)*mass ||
      BigInt(N)*peak(sum)>BigInt(M/2+1)*mass) throw Error("flattening");
  blocks++;
}

for (const N of [4,8,16,32]) {
  const index = Array.from({length:N},(_,i) => i);
  const laws = [
    index.map(i => BigInt(i+1)),
    index.map(i => BigInt((i*i+3*i)%7+1)),
    index.map(i => i===0 ? 3n : i===1 ? 1n : 0n),
    index.map(i => BigInt(i%2===0 ? i+1 : 0))
  ];
  for (const y of laws) {
    for (const a of laws) checkTents(a,y);
    for (let M=2; M<=N; M*=2) checkBlock(y,M);
  }
  // Deterministic low bit: convolution never fills the odd residues.
  // The first two low bits fixed also violate the M=2 peak bound.
  const bad = index.map(i => i%4 ? 0n : BigInt(i+1));
  const sum = power(diff(bad),N*N);
  if (sum.some((x,i) => i%4 && x) || BigInt(N)*peak(sum)<=2n*total(sum))
    throw Error("concentrated low digits");
  examples++;
}
console.log("tent inequalities",tents,"character checks",characters,
            "flattened blocks",blocks,"counterexamples",examples);
