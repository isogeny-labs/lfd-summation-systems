"use strict";

// Exact counts over an odd prime power Q, supplied as BigInt.
// In law mode area is the sum of ranks at indices s < i <= subtree height.
// State fields: n degree, r final rank, u last drop index (-1 if none),
// l rank just before that drop. The dyadic tree also tracks v (depth),
// c (orbit count clipped to two) and o (a simple terminal option).
function valuation(x) {
  let a = 0;
  while (!(x & 1n)) {
    a++;
    x >>= 1n;
  }
  return a;
}

function integerLog(n) {
  return n.toString(2).length - 1;
}

function empty() {
  return {n: 0, r: 0, u: -1, l: 0, area: 0n, v: -1, c: 0, o: false};
}

function put(table, state, count) {
  if (!count) return;
  const {n, r, u, l, v, c, o} = state;
  const key = [n, r, u, l, state.area, v, c, +o].join(",");
  const old = table.get(key);
  if (old) old.count += count;
  else table.set(key, {state, count});
}

function unit() {
  const t = new Map();
  put(t, empty(), 1n);
  return t;
}

function pairs(left, right, limit, visit) {
  for (const a of left.values()) {
    for (const b of right.values()) {
      if (a.state.n + b.state.n <= limit) {
        visit(a.state, b.state, a.count * b.count);
      }
    }
  }
}

// The two lifted subtrees are either independent or conjugate.
// In the latter case a choice on one side determines the entire pair.
function tree(q, m, height, limit, start, special, laws) {
  const a = valuation(q - 1n);
  const c = valuation(q * q - 1n) - 1;
  const orbitLog = e => e <= a ? 0 : Math.max(1, e - c);
  const memo = new Map();

  function visit(h, e) {
    const key = h + "," + e;
    if (memo.has(key)) return memo.get(key);
    const out = new Map();
    memo.set(key, out);
    if (h === 0) {
      for (let n = 0; n <= limit; n++) {
        const x = {...empty(), n, r: n};
        if (special && n) {
          x.v = e;
          x.c = 1;
          x.o = n === 1 && e <= start + 1;
        }
        put(out, x, 1n);
      }
      return out;
    }

    const swapped = e > 0 && orbitLog(e + 1) > orbitLog(e);
    function merge(x, y, count) {
      const r = Math.max(x.r, y.r);
      const area = x.area + y.area + (laws && h > start ? BigInt(r) : 0n);
      if (!x.n || !y.n) {
        put(out, {...(x.n ? x : y), area}, count);
        return;
      }
      put(out, {
        n: x.n + y.n, r, area,
        u: h - 1, l: x.r + y.r,
        v: Math.max(x.v, y.v), c: swapped ? x.c : Math.min(2, x.c + y.c),
        o: x.o || y.o
      }, count);
    }
    const child = visit(h - 1, e + 1);
    if (swapped) {
      for (const {state, count} of child.values()) {
        if (2 * state.n <= limit) merge(state, state, count);
      }
    } else {
      pairs(child, e ? child : visit(h - 1, 0), limit, merge);
    }
    return out;
  }

  const result = new Map();
  for (const {state: x, count} of visit(height, 0).values()) {
    put(result, {...x, n: m * x.n, r: m * x.r, l: m * x.l, area: BigInt(m) * x.area}, count);
  }
  return result;
}

// Disjoint odd components cannot collide, so their ranks add.
function union(x, y) {
  const u = Math.max(x.u, y.u);
  const before = z => z.u === u ? z.l : z.r;
  return {...empty(), n: x.n + y.n, r: x.r + y.r, area: x.area + y.area,
    u, l: before(x) + before(y)};
}

function product(left, right, d) {
  const out = new Map();
  pairs(left, right, d, (x, y, count) => put(out, union(x, y), count));
  return out;
}

function repeat(block, copies, m, d) {
  // Choose j occupied odd orbits, then assign one nonempty pattern per orbit.
  const positive = new Map();
  for (const {state, count} of block.values()) {
    if (state.n) put(positive, state, count);
  }
  const sum = unit();
  let power = unit(), choose = 1n;
  for (let j = 1; j * m <= d && BigInt(j) <= copies; j++) {
    choose = choose * (copies + 1n - BigInt(j)) / BigInt(j);
    power = product(power, positive, d);
    for (const {state, count} of power.values()) put(sum, state, count * choose);
  }
  return sum;
}

function onsets(x, dyadic, s) {
  const {n, r, u, l} = x;
  const {v, c, o} = dyadic;
  if (dyadic.n === n && dyadic.r === 1) {
    const k = Math.max(s + 1, v + Number(v >= s + 2 && u === v - 1));
    return [k, k];
  }
  const delay = rank => rank <= 2 ? 1 : 1 + integerLog(rank - 1);
  const k = u > s ? u + delay(l) : s + delay(r);
  if (r === 2 && dyadic.r === 1) {
    const t = Math.max(k, v);
    return [k, t + Number(t === s + 1 && c === 2)];
  }
  return [k, k + Number(k === s + 1 && o)];
}

function lawKey(x, dyadic, s, J, laws) {
  const values = onsets(x, dyadic, s);
  if (!laws) return values.join(",");
  const allGrid = dyadic.n === x.n && dyadic.r === 1;
  const rank = BigInt(x.r);
  // The rank sum beyond J is constant. Only finitely many final caps bind.
  let beta = x.area - (BigInt(Math.max(J, s)) + 1n) * rank;
  if (!allGrid) {
    beta += 1n;
    for (let cap = 2n; cap < rank; cap *= 2n) beta -= rank - cap;
  }
  const low = allGrid ? x.n : 0;
  const high = !allGrid && x.r === 2 && dyadic.r === 1 ? dyadic.n : low;
  return [...values, x.r, beta, low, high].join(",");
}

function inventory(Q, d, s, laws) {
  if (typeof Q !== "bigint" || Q < 3n || !(Q & 1n) ||
      !Number.isSafeInteger(d) || d < 1 || !Number.isSafeInteger(s) ||
      s < (d === 1 ? 0 : 1 + integerLog(d - 1)) || s + 2 * d >= Number.MAX_SAFE_INTEGER) {
    throw new RangeError("Expected an odd prime power, degree >= 1 and valid start");
  }
  const J = valuation(Q * Q - 1n) - 1 + integerLog(d);
  const dyadic = tree(Q, 1, J, d, s, true, laws);
  const exact = [0n];
  let rest = unit();
  for (let z = 1; z <= d; z++) {
    put(rest, {...empty(), n: z, r: 1, u: z > 1 ? integerLog(z - 1) : -1,
      l: z > 1 ? 2 : 0, area: laws ? BigInt(Math.max(0, J - s)) : 0n}, 1n);
  }
  let q = 1n;
  for (let m = 1; m <= d; m++) {
    q *= Q;
    let elements = (q - 1n) >> BigInt(valuation(q - 1n));
    for (let j = 1; j < m; j++) if (m % j === 0) elements -= exact[j];
    exact.push(elements);
    const copies = elements / BigInt(m) - (m === 1 ? 1n : 0n);
    if (!copies) continue;
    const block = tree(q, m, J, Math.floor(d / m), s, false, laws);
    rest = product(rest, repeat(block, copies, m, d), d);
  }

  const counts = new Map();
  let total = 0n;
  pairs(dyadic, rest, d, (a, b, count) => {
    if (a.n + b.n !== d) return;
    const key = lawKey(union(a, b), a, s, J, laws);
    counts.set(key, (counts.get(key) || 0n) + count);
    total += count;
  });
  if (total !== q) throw new Error("Incorrect total mass");
  return counts;
}

function histogram(Q, d, s) {
  return inventory(Q, d, s, false);
}

function affineLaws(Q, d, s) {
  return inventory(Q, d, s, true);
}

module.exports = {histogram, affineLaws};
