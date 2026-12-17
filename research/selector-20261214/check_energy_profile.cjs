"use strict";

const {binaryPrefix, norm} = require("./endpoint_bounds.cjs");
const {columns, descend, cylinderRow, rawMass} = require("./cylinders.cjs");
const A = columns(2);
const coefficients = binaryPrefix(2, 11);

// Q = 2R at h=2, in the basis 1, sqrt(17).
function Q([x,y]) {
  return [2n*x*x + 5n*x*y + 2n*y*y, -x*y];
}

function mul([a,b], [c,d]) {
  return [a*c+17n*b*d,a*d+b*c];
}

// Start with lambda_2^k Q(root). Multiply the conditional probabilities
// computed from sibling sums, then divide by Q(row) for the local pair sum.
function weightedSum(index, scale, sum) {
  let v = cylinderRow(A,1), num = scale, den = [1n,0n];
  for (const bit of index.toString(2).slice(1)) {
    const children = A.map(m => descend(v,m));
    const [[a,b],[c,d]] = children.map(Q);
    v = children[bit];
    num = mul(num,Q(v));
    den = mul(den,[a+c,b+d]);
  }
  return reweight(num,mul(den,Q(v)),sum);
}

// Rationalize the denominator and check exact cancellation.
function reweight([a,b], [c,d], sum) {
  const den = c*c - 17n*d*d, num = (a*c - 17n*b*d)*sum;
  if (b*c !== a*d || !den || num !== den*sum) throw Error("quadratic ratio");
  return num / den;
}

let cases = 0, prefixes = 0;
function check(n, k, extra, radius) {
  const N = 2**n, B = 2**k, H = N/B, s = 2**extra;
  // Full ordered-pair enumeration using coefficients on [1,2).
  const mass = Array.from({length:N}, (_,i) =>
    norm(coefficients.slice((N+i)*s,(N+i+1)*s)));
  const direct = [0n,0n,0n];
  for (let i=0; i<N; i++) for (let j=0; j<N; j++) {
    const gap = Math.abs(i-j), d = Math.min(gap,N-gap);
    if (d > radius) continue;
    const part = gap > N/2 ? 2 : Math.floor(i/H) === Math.floor(j/H) ? 0 : 1;
    direct[part] += BigInt(radius+1-d)*mass[i]*mass[j];
  }

  // Local sums use only descendants of the prefix row.
  const local = [0n,0n,0n], grid = [];
  let [a,b] = Q(cylinderRow(A,1));
  for (let t=0; t<k; t++) [a,b] = [a+17n*b,a+b]; // multiply by lambda_2
  const scale = [a,b];
  for (let j=0; j<B; j++) {
    const row = cylinderRow(A,B+j), q = Q(row);
    a -= q[0]; b -= q[1];
    let rows = [row];
    for (let t=k; t<n; t++) rows = rows.flatMap(v => A.map(m => descend(v,m)));
    const w = rows.map(v => rawMass(v,A,extra));
    grid.push(...w);
    let sum = 0n;
    for (let d=0; d<=radius; d++) for (let i=d; i<H; i++)
      sum += BigInt((d ? 2 : 1)*(radius+1-d))*w[i]*w[i-d];
    local[0] += weightedSum(B+j,scale,sum);
    prefixes++;
  }
  if (a || b) throw Error("prefix law");
  // radius < H, so a forward displacement crosses at most one boundary.
  for (let edge=H; edge<=N; edge+=H) for (let d=1; d<=radius; d++)
    for (let i=edge-d; i<edge; i++)
      local[edge === N ? 2 : 1] += 2n*BigInt(radius+1-d)*grid[i]*grid[(i+d)%N];
  if (local.some((t,i) => t !== direct[i])) throw Error("pair decomposition");
  cases++;
}

for (let n=3; n<=8; n++) for (let k=1; k<n; k++) {
  const H = 2**(n-k);
  for (const extra of [0,2]) for (const r of new Set([1,H/2,H-1])) check(n,k,extra,r);
}
console.log("dyadic cases",cases,"prefix weights",prefixes,"pair sums",3*cases);
