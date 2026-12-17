"use strict";

// Integer masses on Z/N, with no probability normalization.
const zero = N => Array(N).fill(0n);
const add = (a,b,w=1n) => a.map((x,i) => x+w*b[i]);
const dot = (a,b) => a.reduce((s,x,i) => s+x*b[i],0n);
const conv = (a,b) => a.map((_,i) =>
  a.reduce((s,x,j) => s+x*b[(i-j+a.length)%a.length],0n));
const rev = a => a.map((_,i) => a[(a.length-i)%a.length]);
const corr = a => conv(a,rev(a));
function push(a,d) {
  const b = zero(a.length);
  a.forEach((x,i) => { b[(d*i)%a.length] += x; });
  return b;
}

// Compare at a primitive Nth root, N a power of two.
// Equality is exact modulo X^(N/2)+1.
function equal(a,b) {
  const h = a.length/2;
  for (let j=0; j<h; j++)
    if (a[j]-b[j] !== a[j+h]-b[j+h]) throw Error("root identity");
}

let squares = 0, modes = 0, moments = 0;
function check(N,seed) {
  const idx = Array.from({length:N},(_,i) => i);
  // A sum of subgroup indicators gives a known integer transform.
  const a = zero(N), f = zero(N);
  for (let size=1; size<=N; size*=2) {
    const w = BigInt((size+seed)%5+1);
    for (let j=0; j<N; j+=N/size) a[j] += w;
    for (let k=0; k<N; k+=size) f[k] += BigInt(size)*w;
  }
  const mix = [[1,1n],[2,3n],[3,BigInt(seed+1)]];
  let mu = zero(N);
  for (const [d,w] of mix) mu = add(mu,push(corr(a),d),w);

  // Test the mixture on signed convolution squares, including
  // noninvertible dilations that collect several masses at one point.
  for (const t of idx) {
    const b = idx.map(i => BigInt((i*i+t*i+seed)%11-5));
    let rhs = 0n;
    for (const [d,w] of mix) {
      const v = conv(push(a,d),b);
      rhs += w*dot(v,v);
    }
    if (dot(mu,corr(b))!==rhs || rhs<0n) throw Error("square");
    squares++;
  }
  const spectrum = idx.map(k => {
    const value = mix.reduce((s,[d,w]) => s+w*f[d*k%N]**2n,0n);
    const constant = zero(N);
    constant[0] = value;
    equal(push(mu,k),constant);
    modes++;
    return value;
  });

  // A finite positive cutoff measure. Compute |F(j/N)|^(2l)
  // at every offset by multiplying phase polynomials. Orthogonality
  // gives N times the squared norm of the l-fold cyclic convolution.
  for (const cutoff of [1,N/4,N/2]) {
    const b = spectrum.map((x,k) => k>0 && k<=cutoff ? x : 0n);
    let offsets = idx.map(j => push(b,j)), power = b;
    for (let l=1; l<=5; l++) {
      if (l>1) {
        power = conv(power,b);
        offsets = offsets.map((v,j) => conv(v,push(b,j)));
      }
      const samples = offsets.map(corr);
      const expected = zero(N);
      expected[0] = BigInt(N)*dot(power,power);
      equal(samples.reduce((s,v) => add(s,v),zero(N)),expected);

      // On either half-period weight the two endpoints by 1/2.
      // Double those weights and all interior weights to clear 1/2.
      for (const sign of [1,-1]) {
        let half = add(samples[0],samples[N/2]);
        for (let j=1; j<N/2; j++)
          half = add(half,samples[(N+sign*j)%N],2n);
        equal(half,expected);
      }
      moments++;
    }
  }
}

for (const N of [4,8,16,32]) for (const seed of [1,2,3]) check(N,seed);
console.log("squares",squares,"modes",modes,"moments",moments,"half-period sums",2*moments);
