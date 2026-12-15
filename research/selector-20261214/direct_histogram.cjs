"use strict";

// Independent small-field oracle. Coefficients are stored low degree first.
// Only for the tiny test fields below. In F9, a+3b labels a+b*i, i^2=-1.
function direct(Q, d, laws = false) {
  const add = (x, y) => Q !== 9 ? (x + y) % Q :
    (x % 3 + y % 3) % 3 + 3 * ((Math.floor(x / 3) + Math.floor(y / 3)) % 3);
  function mul(x, y) {
    if (Q !== 9) return x * y % Q;
    const a = x % 3, b = Math.floor(x / 3), c = y % 3, f = Math.floor(y / 3);
    return (a * c - b * f + 9) % 3 + 3 * ((a * f + b * c) % 3);
  }
  const sub = (x, y) => Q !== 9 ? (x + Q - y) % Q : add(x, mul(2, y));
  const encode = p => p.reduceRight((t, x) => Q * t + x, 0);
  function decode(t) {
    const p = [];
    while (t) {
      p.push(t % Q);
      t = Math.floor(t / Q);
    }
    return p;
  }
  function divide(a, b) {
    const r = a.slice(), q = [];
    for (let i = r.length - b.length; i >= 0; i--) {
      const c = r[i + b.length - 1];
      q[i] = c;
      for (let j = 0; j < b.length; j++) r[i+j] = sub(r[i+j], mul(b[j], c));
    }
    return [q, r.slice(0, b.length - 1)];
  }
  function multiply(a, b, p) {
    if (!a.length || !b.length) return [];
    const r = Array(a.length + b.length - 1).fill(0);
    for (let i = 0; i < a.length; i++) {
      for (let j = 0; j < b.length; j++) r[i+j] = add(r[i+j], mul(a[i], b[j]));
    }
    return divide(r, p)[1];
  }
  function rank(x, p) {
    const pivots = [], size = p.length - 1;
    let v = [1];
    for (let k = 0; k < size; k++) {
      const row = Array.from({length: size}, (_, j) => v[j] || 0);
      for (let j = 0; j < size; j++) {
        if (!row[j]) continue;
        const hit = pivots[j];
        if (!hit) {
          pivots[j] = row;
          break;
        }
        const a = hit[j], b = row[j];
        for (let h = j; h < size; h++) row[h] = sub(mul(row[h], a), mul(b, hit[h]));
      }
      if (!row.some(Boolean)) return k;
      v = multiply(v, x, p);
    }
    return size;
  }

  const v2 = x => x % 2 ? 0 : 1 + v2(x / 2);
  const J = v2(Q * Q - 1) - 1 + Math.floor(Math.log2(d));
  const w = Math.ceil(Math.log2(d)), stop = J + 2 * w + 4;
  const cache = new Map();
  function profile(id) {
    if (cache.has(id)) return cache.get(id);
    const p = decode(id), ranks = [];
    let x = divide([0, 1], p)[1], grid = Infinity;
    for (let i = 0; i <= stop; i++) {
      ranks.push(rank(x, p));
      if (encode(x) === 1) grid = Math.min(i, grid);
      x = multiply(x, x, p);
    }
    const data = {id, p, grid, ranks, degree: p.length - 1};
    cache.set(id, data);
    return data;
  }

  // Trial division followed by exhaustive subsets of the simple grid factors.
  const irreducible = [], factors = new Map();
  for (let e = 1; e <= d; e++) {
    for (let id = Q ** e; id < 2 * Q ** e; id++) {
      const p = decode(id);
      const f = irreducible.find(z => 2 * z.degree <= e && !divide(p, z.p)[1].some(Boolean));
      if (!f) {
        irreducible.push(profile(id));
        factors.set(id, [id]);
      } else {
        factors.set(id, [f.id, ...factors.get(encode(divide(p, f.p)[0]))]);
      }
    }
  }
  const hist = [new Map(), new Map()];
  for (let id = Q ** d; id < 2 * Q ** d; id++) {
    const p = profile(id), ff = factors.get(id);
    const eligible = ff.filter(f => ff.indexOf(f) === ff.lastIndexOf(f) && profile(f).grid <= stop);
    const options = [];
    for (let mask = 0; mask < 2 ** eligible.length; mask++) {
      let other = p.p, depth = 0;
      for (let j = 0; j < eligible.length; j++) {
        if (!(mask & (1 << j))) continue;
        const f = profile(eligible[j]);
        other = divide(other, f.p)[0];
        depth = Math.max(depth, f.grid);
      }
      const a = profile(encode(divide(p.p, other)[0])), b = profile(encode(other));
      options.push({mask, depth, a, b});
    }
    for (let h = 0; h <= 1; h++) {
      const s = w + h, rows = [];
      for (let k = s + 1; k <= stop; k++) {
        let cost = Infinity, mins = [];
        for (const {mask, depth, a, b} of options) {
          if (depth > k) continue;
          let price = Number(b.degree > 0);
          for (let i = s + 1; i < k; i++) {
            price += Math.min(2 ** (k-i-1), a.ranks[i]) + Math.min(2 ** (k-i), b.ranks[i]);
          }
          if (price < cost) {
            cost = price;
            mins = [];
          }
          if (price === cost) mins.push(mask);
        }
        if (!mins.every(x => (x & mins[0]) === mins[0])) throw Error("least divisor");
        rows[k] = {cost, least: mins[0], all: mins.join("/")};
      }
      const end = rows[stop], slope = end.cost - rows[stop-1].cost;
      if (slope !== p.ranks[J]) throw Error("slope");
      let K = s + 1, T = s + 1;
      for (let k = s + 1; k < stop; k++) {
        const ok = rows[k].cost === end.cost - (stop-k) * slope;
        if (!ok || rows[k].least !== end.least) K = k + 1;
        if (!ok || rows[k].all !== end.all) T = k + 1;
      }
      const values = [K, T];
      if (laws) {
        const masks = end.all.split("/").map(Number);
        const last = masks[masks.length - 1];
        if (!masks.every(x => (last & x) === x)) throw Error("greatest divisor");
        values.push(slope, end.cost - stop * slope,
          options[end.least].a.degree, options[last].a.degree);
      }
      const key = values.join(",");
      hist[h].set(key, (hist[h].get(key) || 0n) + 1n);
    }
  }
  return hist;
}

module.exports = {direct};
