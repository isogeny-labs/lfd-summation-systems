"use strict";

const {slopeLoss} = require("./slope_loss.cjs");
const {affineLaws} = require("./stage_histogram.cjs");

// Independent one-variable count with all collisions excluded.
// Each occupied odd component has a single return-fixed dyadic label.
function noLoss(q, limit) {
  const exact = [0n], counts = [1n];
  const log = Array.from({length: limit + 1}, (_, n) => n % 2 ? 1n : -1n);
  for (let m = 1; m <= limit; m++) {
    const order = q ** BigInt(m) - 1n;
    let y = 1n;
    while (order % (2n * y) === 0n) y *= 2n;
    let e = order / y;
    for (let j = 1; j < m; j++) if (m % j === 0) e -= exact[j];
    exact.push(e);
    for (let n = m; n <= limit; n += m) {
      log[n] += e * (1n - (1n - y) ** BigInt(n / m));
    }
  }
  for (let n = 1; n <= limit; n++) {
    let total = 0n;
    for (let j = 1; j <= n; j++) total += counts[n-j] * log[j];
    if (total % BigInt(n)) throw Error("nonintegral no-loss count");
    counts.push(total / BigInt(n));
  }
  return counts;
}

let checks = 0, noLossChecks = 0;
for (const q of [3n, 5n, 7n, 9n, 17n, 27n, 97n, 257n]) {
  const rows = slopeLoss(q, 64);
  const expected = noLoss(q, 64);
  for (let d = 1; d <= 64; d++) {
    if (rows[d][0] !== expected[d]) throw Error("no-loss " + q + "/" + d);
    noLossChecks++;
    if (d > 8) continue;
    const projection = Array(d+1).fill(0n);
    for (const [key, count] of affineLaws(q, d, Math.ceil(Math.log2(d)))) {
      const rank = Number(key.split(",")[2]);
      projection[d-rank] += count;
    }
    if (projection.join() !== rows[d].join()) throw Error("distribution " + q + "/" + d);
    checks++;
  }
  if (q <= 5n) console.log("Q", String(q), "at d=64, no loss", String(rows[64][0]));
}
console.log("full distributions", checks, "no-loss coefficients", noLossChecks);
