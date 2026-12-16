"use strict";

let entropy = 0, splits = 0, greedy = 0;

// Uniform law on A distinct n-bit words. The shifted law samples a
// starting position uniformly and reads the periodic extension.
function checkEntropy(words,n) {
  const A = BigInt(words.length), M = A*BigInt(n);
  const base = M**M;
  for (let l=1; l<=n; l++) {
    const counts = Array(1<<l).fill(0n);
    for (const w of words) {
      const cyclic = w+w;
      for (let j=0; j<n; j++) counts[parseInt(cyclic.slice(j,j+l),2)]++;
    }
    if (counts.reduce((a,b) => a+b,0n)!==M) throw Error("block mass");
    // Multiply l H_n <= n H_l + 2 l^2 by A and exponentiate base two.
    const left = counts.reduce((p,c) => c ? p*c**c : p,A**(A*BigInt(l)));
    if (left > base * 2n**(2n*A*BigInt(l*l))) throw Error("entropy");
    // Periodic windows cover each digit exactly l times, so Shearer's
    // inequality and concavity also give the stronger zero-loss bound.
    if (left > base) throw Error("cyclic entropy");
    entropy++;
  }
}

// F(w) = 2^(-changes(w)) is submultiplicative. Test all cuts and all
// length-l windows inside the word, without wrapping across either end.
function changes(w) {
  let c = 0;
  for (let j=1; j<w.length; j++) if (w[j]!==w[j-1]) c++;
  return c;
}
function checkWord(w,n) {
  const cost = changes(w);
  for (let j=1; j<n; j++) {
    const parts = changes(w.slice(0,j)) + changes(w.slice(j));
    if (parts>cost || cost-parts!==Number(w[j-1]!==w[j])) throw Error("split");
    splits++;
  }
  for (let l=1; l<=n; l++) {
    // Greedily pack bad windows (F <= 1/2), then compare with the
    // optimum obtained by including or excluding the last window.
    let bad = 0, chosen = 0, next = 0, penalty = 0;
    const best = Array(n+1).fill(0);
    for (let j=0; j+l<=n; j++) {
      const c = changes(w.slice(j,j+l));
      best[j+l] = Math.max(best[j+l-1],best[j]+Number(c>0));
      if (!c) continue;
      bad++;
      if (j<next) continue;
      chosen++;
      next = j+l;
      penalty += c;
    }
    if (chosen!==best[n] || bad>l*chosen) throw Error("disjoint count");
    if (chosen>penalty || penalty>cost) throw Error("block penalty");
    greedy++;
  }
}

for (let n=1; n<=10; n++) {
  const words = Array.from({length:1<<n},(_,i) => i.toString(2).padStart(n,"0"));
  for (const w of words) checkWord(w,n);
  if (n<=4) {
    for (let mask=1; mask<(1<<words.length); mask++)
      checkEntropy(words.filter((_,i) => mask & (1<<i)),n);
  } else {
    checkEntropy(words,n);
    for (let j=0; j<n; j++) checkEntropy(words.filter(w => changes(w)===j),n);
  }
}
console.log("entropy bounds",entropy,"word splits",splits,"greedy packings",greedy);
