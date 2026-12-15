"use strict";

const {columns, descend} = require("./cylinders.cjs");
const {binaryPrefix, norm} = require("./endpoint_bounds.cjs");
const A = columns(2);

// The three forms span the quadratic polynomials homogeneous of degree two.
// The first pair and the eigenvalues use the basis 1, sqrt(17).
function forms([x,y]) {
  const a = 2n*(x*x+y*y)+5n*x*y;
  return [[a,-x*y],[a,x*y],[x*x-y*y,0n]];
}
const eigenvalues = [[1n,1n],[1n,-1n],[4n,0n]];
// Evaluation at these three points determines all three coefficients.
for (const v of [[1n,0n],[0n,1n],[1n,1n]]) {
  const [left,right] = A.map(M => forms(descend(v,M)));
  forms(v).forEach(([a,b],i) => {
    const [c,d] = eigenvalues[i];
    if (left[i][0]+right[i][0] !== a*c+17n*b*d ||
        left[i][1]+right[i][1] !== a*d+b*c) throw Error("quadratic transfer");
  });
}

// 103/25 < sqrt(17) < 17/4, so 0 < 5-sqrt(17) < 1.
// Thus the first form is positive definite and lambda_2 lies in (128/25,21/4).
if (103n**2n >= 17n*25n**2n || 17n*4n**2n >= 17n**2n) throw Error("radical");
const det = A.map(([[a,b],[c,d]]) => a*d-b*c);
if (det.some(d => d !== -2n)) throw Error("section determinant");
// Both the normalized exterior-square sum and the larger absolute
// subleading eigenvalue ratio are 4/lambda_2.
if (5n*(-det[0]-det[1])*25n >= 4n*128n) throw Error("wedge ratio");
// In the first form's metric each A_i/sqrt(lambda_2) is a contraction
// by transfer. Its smaller squared singular value is at least det^2/lambda_2^2.
// Each digit probability therefore exceeds 1/8, bounding its sibling by 7/8.
for (const d of det) {
  if (8n*d*d*4n**2n <= 21n**2n) throw Error("digit bound");
}

// lambda^10 <= S_10. Certify (2 lambda_2)^100 > 2 S_10^20,
// so beta = log_2(2 lambda_2/lambda^2) exceeds 1/100.
const S = norm(binaryPrefix(2,10));
if (S !== 107216n || (2n*128n)**100n <= 2n*25n**100n*S**20n) throw Error("beta");
console.log("quadratic identities 9, wedge < 4/5, digits < 7/8, S10",String(S),"beta > 1/100");
