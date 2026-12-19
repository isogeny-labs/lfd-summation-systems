# Direct sign resolvent: three-block aggregate weight sieve

Lead LFD-ECC2K130-JACOBIAN, 2026-12-13 UTC. Conditional necessary-condition proof for the exceptional ordinary (1,131) sign-resolvent branch profile, not general Jacobian nonexistence.

## Custody
Draft #523, branch research/jacobian-signature-receipt-20261210, predecessor e91057c696639f6aa24f2e45e18c2fa69a7296d4, ACTIVE-only claim dbaec497ab9fe87f4834dbb66444c82ca5207e05. Live base c480975d7b83d30c0636dcdfb4b0f159aafed122; AGENTS 16dce767a08cc83c1157f1f9f2465051ba118615, goal brief 3a3e94b050f1960a7ea721aea729f582f8885dfd; scoped docs and session-log AGENTS 404. #165/#168/#173 merged; exact open lead search returns only #523; bounded writer released at preflight. Workspace #432 predecessor 5899e1dc98e6ef94661ee38de90d444e5312138f, ACTIVE-only claim 25615df2c0d4445f85047edab008f544ca27762f. Prior joint proof blob ba801ecd721a414407411724d13f47f242729486, trace dual 72f5dec6d6cca17c08db77eef23cc93c649db0b9, unique torsor 87d4b9059ca83d675a3d16308908b20c49d86fb7. Live workspace lead search and recovery note 7a79fe33ca29674af5a3462223e3b2acd8cc269f, research-kb README 5fe9157330e77dd0cecf18aa7a2b8a2b2d8e761f checked; dedicated KB/atlas interfaces not exposed, no absence claim. Local git ls-remote failed DNS; connected API used. Atomic tree attempt failed before creation because fetch_commit omitted tree metadata; use sequential contents commits, reread draft before each. No frozen change or target dispatch.

Question: extend the aggregate necessary sign-weight bound to degree ten. Direct enumeration of 2^41 base supports loses too much at 185 active high-degree bits. Instead average over the admissible low-sign set and use its exact Fourier L1 mass. This does not preserve uniformity in every individually fixed low sign vector.

## 1. Degree ten
Inherit the marked model y^2+y=t+b+r/p with p monic irreducible of degree 131, deg r<131 and b in F2; low sign map surjective through degree seven. A nonempty support with squarefree product Q annihilates the linear sign map iff deg Q is even and p divides Q'. All statements conditional on this and the direct trigonal point profiles.

Recurrence s_0=2,s_1=-1,s_m=-s_(m-1)-2s_(m-2) gives s_10=57 and N_C(10)=1082. There are (1024-32-4+2)/10=99 degree-ten places. Infinity contributes 2; degree-one and degree-two finite 3-cycle fibers contribute zero (exponents 10 and 5). The degree-five profiles (0,4,2) and (1,1,4) contribute 60 and 30 respectively: at even exponent transpositions fix three letters, 3-cycles fix none. Thus degree-ten profiles (x,y,z) satisfy x+y+z=99, 3x+y=K, K=102 or 105. Nonnegativity gives x=2..34 or 3..35 respectively, and in either case split weight x+z=99-K+3x belongs to exactly {3,6,...,99}. Zero is excluded even though it has the right residue. The three necessary residues at degrees 8,9,10 are (2,0,0) mod 3.

## 2. Exact low-sign Fourier mass
Let f(U) indicate admissibility of the 41 low split bits, density delta=B/2^41, B=10773*87381=941355513. Five individual bits (degrees 1,2,3) are fixed; other blocks have lengths 3,6,9,18 and weights {2}, {2,5}, {2,5,8}, {1,4,7,10,13,16}. Use normalized binary Fourier coefficients. For a block of length m, weight set W, write

B_m=sum_{w in W} binom(m,w),
A_m=sum_{k=0}^m binom(m,k) |sum_{w in W} sum_{j=0}^k (-1)^j binom(k,j) binom(m-k,w-j)|.

Out-of-range binomials are zero. Grouping vectors by weight and intersection with a character support proves the Fourier L1 norm divided by density is A_m/B_m. Disjoint factors multiply; fixed bits each contribute ratio 2. Exact sums:
m | A_m | B_m
---|---:|---:
3 | 12 | 3
6 | 210 | 21
9 | 4032 | 171
18 | 32831658 | 87381

Thus ||fhat||_1/delta=A/B with A=10674901041315840, B=941355513, about 1.134e7 rather than 2^41 for arbitrary fixed low conditioning. This is exact, not a random-code model.

## 3. Aggregate three-block bound
M=(2^131-2)/131 branch polynomials. Total weighted length through degree ten is 976+990=1966. For nonempty Q, Q' is a nonzero square W^2, deg W<=982, so at most seven degree-131 irreducibles divide W. Any fixed nonzero support character has nonzero expectation for at most seven p by the relation criterion; affine shifts only affect signs.

For j=(j8,j9,j10) nonzero in {0,1,2}^3, g_j=omega^(sum j_d X_d) with omega primitive cube root and X_d split weights. Its active blocks have combined length n in {30,56,86,99,129,155,185}. Inactive Fourier coordinates vanish unless their support is zero; on active coordinates a weight-h coefficient has magnitude 2^-n (sqrt(3))^h. Thus ||ghat_j||_1=((1+sqrt(3))/2)^n and |ghat_j(0)|=2^-n.

Under uniform (b,r), E f=delta for every p by low-sign surjectivity. Expand E[g_j|f=1]=E[f*g_j]/delta by Fourier on disjoint blocks. The zero support contributes ghat_j(0). Every other term vanishes unless its combined support is a relation. Taking absolute values, summing over p and interchanging finite sums gives

(1/M) sum_p |E[g_j|f=1]-ghat_j(0)| <= (7/M)*(A/B)*((1+sqrt(3))/2)^n.

No independence or random-code premise. Let T_p be the probability of the three necessary residues given f=1. The cube-root filter has 2^|J| frequencies for each nonempty active block set J. With n_J its combined length, the triangle inequality bounds

(1/M) sum_p |T_p-1/27| <= (1/27) sum_{J nonempty} 2^|J| [2^-n_J+(7/M)*(A/B)*((1+sqrt(3))/2)^n_J] < 2^-16,

using sqrt(3)<26/15 and the exact integer checks below. The independent-binomial deviation is accounted for by the first term. Therefore the aggregate number of marked equations satisfying necessary signs through ten is strictly less than M*10773*87381*2^91*(1/27+2^-16), more than 80-fold pruning relative to the exact degree-six count. By Markov, fraction of p with |T_p-1/27|>=2^-6 is <2^-10. This is for the whole low-admissible population per p, not every individually labeled low fiber; actual permitted weights are a subset of the residue event. Not uniform per-p nonexistence, a lower bound, measured speed or a curve count.

## 4. Arithmetic verification and controls
Twelve exact integer assertions executed in connector JavaScript BigInt (arithmetic checks of written proof, not new scientific simulation):
```js
function C(n,k){if(k<0||k>n)return 0n;let x=1n;for(let i=1;i<=k;i++)x=x*BigInt(n-i+1)/BigInt(i);return x}
const rows=[[3,[2],12n,3n],[6,[2,5],210n,21n],[9,[2,5,8],4032n,171n],[18,[1,4,7,10,13,16],32831658n,87381n]];
let A=32n,B=1n;const checks=[];
for(const [n,ws,a0,b0] of rows){let a=0n,b=ws.reduce((s,w)=>s+C(n,w),0n);for(let k=0;k<=n;k++){let z=0n;for(const w of ws)for(let j=0;j<=k;j++)z+=((j&1)?-1n:1n)*C(k,j)*C(n-k,w-j);a+=C(n,k)*(z<0n?-z:z)}checks.push(a===a0&&b===b0);A*=a;B*=b}
let s=[2n,-1n];for(let i=2;i<=10;i++)s.push(-s[i-1]-2n*s[i-2]);checks.push(s[10]===57n);
for(let K of [102,105]){let v=new Set();for(let x=0;x<=99;x++){let y=K-3*x,z=99-x-y;if(y>=0&&z>=0)v.add(x+z)}checks.push(v.size===33&&Array.from({length:33},(_,i)=>3*(i+1)).every(x=>v.has(x)))}
let M=((1n<<131n)-2n)/131n,q=30n**185n,err=0n,base=0n;
for(let mask=1;mask<8;mask++){let n=0,k=0;for(let i=0;i<3;i++)if(mask&(1<<i)){n+=[30,56,99][i];k++}let m=1n<<BigInt(k);err+=m*7n*A*41n**BigInt(n)*30n**BigInt(185-n);base+=m*(1n<<BigInt(185-n))}
let eD=27n*M*B*q,bD=27n*(1n<<185n);
checks.push(3n*15n**2n<26n**2n,1966===976+99*10,Math.floor(982/131)===7,(err*bD+base*eD)*(1n<<16n)<eD*bD,80n*87381n*((1n<<16n)+27n)<27n*(1n<<34n));
if(!checks.every(Boolean))throw Error("arithmetic control failed");
```
All passed; rational incidence upper bound ~0.000014170206408, independent-binomial term ~6.8987e-11. Matched written controls: all low vectors allowed gives ratio 1, one fixed low vector ratio 2^41; empty Q=1 must be separated (derivative zero); degree-ten weight zero fails exact profile; inactive blocks cannot be counted as active; independent traces give exactly independent-binomial moments; triangle bound allows aligned affine phases. No multiplication of differently conditioned filters.

GPT-6.2, exact build, reasoning effort, provider session ID and concurrency cap not exposed; no delegation/effort interface, peak one coordinator. Run hash rh1-ff81d94ea8f923bf recomputed with printf/sha256sum over frozen run-hash/v1. Local rustc/cargo absent; no new Rust or finite-field execution, randomized trial, concrete B, independent scientific reviewer, aggregate CI or target dispatch. Standing unchanged.

Next: naive extension to degree eleven (186 additional bits) makes this L1 incidence bound vacuous; seek structural exceptional-p restriction or concrete B and unique cubic character instead. Coprime incidence <131, actual identity-bound geometry/full local module, independent review and general realization remain open. Keep draft, no merge requested.
