"use strict";

const {affineLaws} = require("./stage_histogram.cjs");
const {lawPolynomials, evaluate, firstCorrection} = require("./field_polynomials.cjs");

let models = 0, cells = 0, predictions = 0, terms = 0;
function check(model, q) {
  const expected = affineLaws(q, model.d, model.s);
  const actual = evaluate(model, q);
  if (expected.size !== actual.size) throw Error("support mismatch");
  for (const [key, count] of expected) {
    if (actual.get(key) !== count) throw Error("prediction " + key);
  }
  predictions++;
}

// Each pair has matching valuations. The second field is not an odd
// extension of the first. Also test beyond the interpolation nodes.
for (const [q, other] of [[3n,11n], [5n,13n], [7n,23n], [17n,49n],
    [31n,223n], [41n,73n], [97n,353n]]) {
  for (let d = 1; d <= 6; d++) {
    const w = Math.ceil(Math.log2(d));
    for (const s of [w, w+1]) {
      const model = lawPolynomials(q, d, s);
      const {leading, corrections} = firstCorrection(q, d, s);
      for (const [key, {num, den}] of model.polynomials) {
        if (num[d] !== (key === leading ? den : 0n)) throw Error("leading " + key);
        if (num[d-1] !== den * (corrections.get(key) || 0n)) throw Error("correction " + key);
        cells++;
      }
      for (const key of corrections.keys()) {
        if (!model.polynomials.has(key)) throw Error("missing correction " + key);
        terms++;
      }
      check(model, other);
      check(model, q ** BigInt(2 * d + 3));
      models++;
    }
  }
}
const example = lawPolynomials(3n, 3, 2);
const p = example.polynomials.get("4,4,3,-9,0,0");
if (p.den !== 1n || p.num.join(",") !== "0,1,-2,1") throw Error("cubic");
let rejected = false;
try {
  evaluate(example, 5n);
} catch (err) {
  if (!(err instanceof RangeError)) throw err;
  rejected = true;
}
if (!rejected) throw Error("wrong stratum");
console.log("models", models, "cells", cells, "corrections", terms, "predictions", predictions);
