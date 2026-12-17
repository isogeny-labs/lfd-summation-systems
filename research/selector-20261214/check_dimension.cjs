"use strict";

// Exact finite cylinder growth bounds for the h=2 pair. Each entry of
// these linear images reaches its extrema at the two interval endpoints.
const abs = x => x < 0n ? -x : x;
function low(x, y) {
  if (x*y <= 0n) return 0n;
  return abs(x) < abs(y) ? abs(x) : abs(y);
}
function root(n) {
  // Use a seed only. The two integer inequalities certify its floor.
  const value = n * 65536n;
  const r = BigInt(Math.floor(Math.sqrt(Number(value))));
  if (r*r > value || (r+1n)*(r+1n) <= value) throw Error("sqrt floor");
  return r;
}

const scale = 32768n;
let leaves = 0, deepest = 0;
function check(left, right, depth) {
  let halfUpper = 0n, halfLower = 0n, threeUpper = 0n, threeLower = 0n;
  let oneUpper = 0n, oneLower = 0n;

  function visit(x, y, z, w, n) {
    if (n === 9 || n === 10) {
      const a = abs(x)+abs(y), b = abs(z)+abs(w);
      const upper = a > b ? a : b;
      const lower = low(x,z) + low(y,w);
      if (n === 9) {
        const r = root(lower);
        halfLower += r;
        threeLower += lower*r;
        oneUpper += upper;
      } else {
        const r = root(upper)+1n;
        halfUpper += r;
        threeUpper += upper*r;
        oneLower += lower;
        return;
      }
    }
    visit(x, x-2n*y, z, z-2n*w, n+1);
    visit(y-2n*x, y, w-2n*z, w, n+1);
  }
  visit(scale, left, scale, right, 0);
  if (25n * halfUpper <= 62n * halfLower &&
      threeUpper <= 4n * threeLower &&
      100n * oneLower >= 309n * oneUpper) {
    leaves++;
    deepest = Math.max(deepest, depth);
    return;
  }
  const mid = (left+right)/2n;
  if (mid <= left || mid >= right) throw Error("unresolved interval");
  check(left, mid, depth+1);
  check(mid, right, depth+1);
}

check(-scale, scale, 0);
// Compare logarithms by raising positive rational numbers to integer powers.
if ((309n**3n)**1000n <= 2n**882n * (16n * 100n**3n)**1000n) throw Error("lower");
if ((62n**2n * 100n)**1000n >= 2n**994n * (25n**2n * 309n)**1000n) throw Error("upper");
console.log("certified intervals", leaves, "maximum depth", deepest);
console.log("0.882 < dimension < 0.994");
