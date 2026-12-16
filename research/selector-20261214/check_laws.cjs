"use strict";

const {histogram, affineLaws} = require("./stage_histogram.cjs");
const {direct} = require("./direct_histogram.cjs");

function equal(actual, expected, label) {
  if (actual.size !== expected.size) throw Error(label + " size");
  for (const [key, n] of expected) {
    if (actual.get(key) !== n) throw Error(label + " at " + key);
  }
}

let profiles = 0;
for (const [q, limit] of [[3, 6], [5, 4], [9, 4], [17, 3]]) {
  for (let d = 1; d <= limit; d++) {
    const truth = direct(q, d, true);
    for (let h = 0; h <= 1; h++) {
      const s = Math.ceil(Math.log2(d)) + h;
      const result = affineLaws(BigInt(q), d, s);
      equal(result, truth[h], [q, d, s].join("/"));
      equal(project(result), histogram(BigInt(q), d, s), "onset projection");
      profiles += q ** d;
    }
  }
}
console.log("direct profiles", profiles);

function project(laws) {
  const projected = new Map();
  for (const [label, count] of laws) {
    const key = label.split(",").slice(0, 2).join(",");
    projected.set(key, (projected.get(key) || 0n) + count);
  }
  return projected;
}

for (const [q, d, s] of [[257n, 8, 3], [27n, 8, 6], [9n, 6, 1000000000000]]) {
  const laws = affineLaws(q, d, s);
  equal(project(laws), histogram(q, d, s), "larger field projection");
  console.log("field", String(q), "law bins", laws.size);
}
