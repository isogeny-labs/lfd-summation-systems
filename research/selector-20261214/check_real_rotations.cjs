"use strict";

const {binaryPrefix, norm} = require("./endpoint_bounds.cjs");

// Fourier coefficients of W=(2-z-z^(-1))^d from frequency -d to d.
function weight(d) {
  let p = [1n];
  for (let l=0; l<d; l++) {
    const q = Array(p.length+2).fill(0n);
    p.forEach((v,i) => { q[i] -= v; q[i+1] += 2n*v; q[i+2] -= v; });
    p = q;
  }
  return p;
}

// Matrices are lists of columns. Apply the right factor first.
function multiply(a,b) {
  return b.map(v => v.map((_,i) => v.reduce((s,x,j) => s+x*a[j][i],0n)));
}

let entries = 0, gaps = 0;
for (const h of [2,4,6,8]) {
  const d = h/2, w = weight(d);
  const basis = Array.from({length:2*d+3}, (_,i) => i-d-1);
  // L_b retains even frequencies after multiplying by W z^(-b).
  const L = [0,1].map(b => basis.map(j => basis.map(i => w[2*i+b-j+d] || 0n)));
  let words = [basis.map(j => basis.map(i => BigInt(i===j)))];
  for (let n=1; n<=8; n++) {
    const N = 2**n, p = binaryPrefix(h,n), sign = (d*n)%2 ? -1n : 1n;
    // Attach the new high bit after processing all lower bits.
    words = L.flatMap(M => words.map(A => multiply(M,A)));
    words.forEach((A,r) => {
      for (const [j,col] of A.entries()) for (const [i,x] of col.entries()) {
        const k = N*basis[i]+r-basis[j]+d*(N-1);
        if (x !== sign*(p[k] || 0n)) throw Error("centered transfer");
        entries++;
      }
      if (h!==2) return;
      if (A.some(col => norm(col)>BigInt(N))) throw Error("operator norm");
      if (r===0 || r===N-1) {
        // The constant words attain the bound on e_0 and e_{-1}.
        const j = r===0 ? 2 : 1;
        if (A[j][j]!==BigInt(N)) throw Error("extremal eigenvalue");
      } else {
        // The induced column norm of A^3 bounds its spectral radius cubed.
        const cube = multiply(A,multiply(A,A));
        if (cube.some(col => norm(col)>=BigInt(N)**3n)) throw Error("period gap");
        gaps++;
      }
    });
  }
}
console.log("centered entries",entries,"mixed period gaps",gaps);
