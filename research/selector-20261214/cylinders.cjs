"use strict";

const {sections} = require("./sections.cjs");

// Columns of A_bit, indexed first by the input monomial.
function columns(h) {
  const basis = Array.from({length:h}, (_, i) =>
    Array.from({length:h}, (_, j) => BigInt(i === j)));
  const images = basis.map(sections);
  return [0,1].map(b => images.map(image => image[b]));
}

function dot(a, b) {
  return a.reduce((sum, x, i) => sum + x*b[i], 0n);
}

// Compose a row functional with a section. A path reads high bits first.
function descend(row, matrix) {
  return matrix.map(col => dot(row, col));
}

function cylinderRow(matrices, index) {
  if (!Number.isSafeInteger(index) || index < 0) throw RangeError("nonnegative index");
  const row = Array(matrices[0].length).fill(0n);
  row[0] = 1n;
  return [...index.toString(2)].reduce((v, b) => descend(v, matrices[b]), row);
}

// Absolute mass on [i,i+1) before division by lambda^depth.
// Replacing i by a finer cylinder index just changes the starting row.
function rawMass(row, matrices, depth) {
  if (!Number.isSafeInteger(depth) || depth < 0) throw RangeError("depth");
  if (!depth) return row[0] < 0n ? -row[0] : row[0];
  return matrices.reduce((sum, a) => sum + rawMass(descend(row,a), matrices, depth-1), 0n);
}

module.exports = {columns, dot, descend, cylinderRow, rawMass};
