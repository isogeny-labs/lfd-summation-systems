"use strict";

const gcd = (a,b) => b ? gcd(b,a%b) : a;
let grids = 0, pairs = 0, covers = 0;

// Shift the intercept by -j/M, |j| <= width. Merge the intervals
// of allowed centers for these exact lines to cover [left,right].
function cover(lo,hi,D,width,left,right) {
  let end = left;
  for (let j=-width; j<=width; j++) {
    if (lo+j*D > end) throw Error("gap between shifted lines");
    end = Math.max(end,hi+j*D);
    if (right<=end) break;
  }
  if (end<right) throw Error("uncovered intercepts");
  covers++;
}

function check(k,m,p,q) {
  const B = 2**k, M = 2**m, N = B*M;
  const D = q*B, A = D+p; // c=p/q, a=A/D=1+c/B
  // All scaled endpoints are integers, with ample room below 2^53.
  if (!Number.isSafeInteger(16*A*N)) throw Error("grid too large");
  for (let i=0; i<N; i++) for (let j=0; j<N; j++) {
    const I = Math.floor(i/M), J = Math.floor(j/M);
    // Range of t for which u-a v=t meets this closed pair, in units
    // of 1/(DN). Subtracting the prefix gives D M [B t-(I-J)].
    const first = D*i-A*(j+1) - D*M*(I-J);
    const last = D*(i+1)-A*j - D*M*(I-J);
    if (first < -3*D*M || last > 3*D*M) throw Error("prefix displacement");

    const diff = (i%M)-(j%M);
    const lo = D*(diff-1), hi = D*(diff+1); // range of DM(U-V)
    // Add DM c X to the target. Its two extrema test ALL admissible
    // intercepts and ALL X in the J prefix, by interval convexity.
    if (first+p*M*J < lo-2*D || last+p*M*(J+1) > hi+2*D)
      throw Error("prefix strip");
    cover(lo,hi,D,2,first+p*M*J,last+p*M*(J+1));

    // Enlarge the X interval to its depth-m parent. Even the sharper
    // radius 2/M works, hence also the relaxed 4/M strip.
    const R = Math.floor(J*M/B);
    if (first+p*B*R < lo-2*D || last+p*B*(R+1) > hi+2*D)
      throw Error("coarse strip");
    cover(lo,hi,D,2,first+p*B*R,last+p*B*(R+1));

    // For the I term use X=u, with the extra -c(I-J)/B in
    // the intercept. At the two extremizing corners u=i/N and
    // u=(i+1)/N respectively. Interpolate between these witnesses.
    const lower = first-p*M*(I-J)+p*i;
    const upper = last-p*M*(I-J)+p*(i+1);
    if (lower < lo-2*D || upper > hi+2*D) throw Error("other prefix");
    cover(lo,hi,D,2,lower,upper);
    pairs++;
  }
  grids++;
}

for (let q=1; q<=4; q++) for (let p=q; p<=2*q; p++) {
  if (gcd(p,q)!==1) continue;
  for (let k=1; k<=5; k++) for (let m=1; m<=k; m++) check(k,m,p,q);
}
console.log("grids",grids,"closed bin pairs",pairs,"strip covers",covers);
