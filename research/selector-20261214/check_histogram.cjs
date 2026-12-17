"use strict";

const {histogram} = require("./stage_histogram.cjs");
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
    const truth = direct(q, d);
    for (let h = 0; h <= 1; h++) {
      const s = Math.ceil(Math.log2(d)) + h;
      equal(histogram(BigInt(q), d, s), truth[h], [q, d, s].join("/"));
      profiles += q ** d;
    }
  }
}
console.log("direct profiles", profiles);

// All nonzero entries from delayed_pairs(257,8,3) in stage_gap.py.
const long = new Map([...histogram(257n, 8, 3)].filter(([key]) => {
  const [k, t] = key.split(",").map(Number);
  return t - k >= 2;
}));
equal(long, new Map([
  ["4,6", 52664n], ["4,7", 105328n], ["4,8", 210656n], ["6,8", 17848832n],
  ["4,9", 1472n], ["6,9", 4096n], ["7,9", 16384n], ["4,10", 128n]
]), "long delays");
const big = 18446744069414584321n;
const result = histogram(big, 4, 2);
if ([...result.values()].reduce((a,b) => a+b, 0n) !== big ** 4n) throw Error("mass");
console.log("long delays", long.size, "large-field bins", result.size);
