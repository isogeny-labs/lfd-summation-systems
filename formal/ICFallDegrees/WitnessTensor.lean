import ICFallDegrees.WitnessCheck

/-!
Executable reconstruction for the eight witness examples. All residues
are natural numbers. Lists of polynomial coefficients run low to high.
-/
namespace ICFallDegrees.WitnessTensor

abbrev Vec := Array Nat
abbrev Mat := Array Vec

def sub (p x y : Nat) := (x + p - y%p) % p

def quad (p a b u v : Nat) : Vec :=
  let A := (sub p u v)^2 % p
  let B := sub p 0 (2*((u+v)*(u*v+a) + 2*b))
  let C := sub p ((sub p (u*v) a)^2) (4*b*(u+v))
  #[C,B,A]

/-- Coefficients of the quadratic form in the coefficients of P
giving Res(P, A Y² + B Y + C). Uses power sums with denominators
cleared. This includes the specializations with A = 0. -/
def weights (p d : Nat) (q : Vec) : Vec := Id.run do
  let C := q[0]!
  let B := q[1]!
  let A := q[2]!
  let mut lucas := #[2,sub p 0 B]
  for k in [2:d+1] do
    lucas := lucas.push (sub p 0 (B*lucas[k-1]! + A*C*lucas[k-2]!))
  let mut out := #[]
  for i in [0:d+1] do
    for j in [0:i+1] do
      let factor := if i == j then 1 else lucas[i-j]!
      out := out.push ((A^(d-i) * C^j * factor) % p)
  return out

def products (p : Nat) (row : Vec) : Vec := Id.run do
  let mut out := #[]
  for i in [0:row.size] do
    for j in [0:i+1] do
      out := out.push (row[i]! * row[j]! % p)
  return out

def dot (p : Nat) (x y : Vec) : Nat := Id.run do
  let mut out := 0
  for i in [0:x.size] do
    out := out + x[i]! * y[i]!
  return out % p

/-- Structural fuel lets the kernel evaluate this same loop. The exponent
halves at every recursive call, so at most p steps are needed for p−2. -/
private def squareMultiply (p e a r : Nat) : Nat → Nat
  | 0 => r
  | fuel+1 =>
    if e == 0 then r else
    squareMultiply p (e/2) (a*a%p) (if e%2 == 1 then r*a%p else r) fuel

def powMod (p x : Nat) : Nat := squareMultiply p (p-2) x 1 p

/-- Coefficients in descending order of ∏ (X−k) for 0 ≤ k < n. -/
private def nodes (p n : Nat) : List Nat :=
  (List.range n).foldl (fun row k =>
    List.zipWith (fun a b => sub p a (k*b)) (row ++ [0]) (0 :: row)) [1]

/-- Synthetic division by X−j, returning coefficients low to high.
The last Horner step (the remainder) is omitted. -/
private def column (p : Nat) (nonconstant : List Nat) (j : Nat) : Vec :=
  let q := nonconstant.foldl (fun row c => ((c+j*row.headD 0)%p) :: row) []
  let den := q.foldr (fun c s => (c+j*s)%p) 0
  let inv := powMod p den
  (q.map (fun c => c*inv%p)).toArray

/-- Row i converts evaluations at the n nodes 0,...,n-1 to coefficient i. -/
def interpolation (p n : Nat) : Mat :=
  let poly := (nodes p n).take n
  let cols := (List.range n).map (column p poly)
  ((List.range n).map fun i => (cols.map (fun col => col[i]!)).toArray).toArray

/-- Append one summand and interpolate in the intermediate variable. -/
def extend (p a b d : Nat) (rows : Mat) : Mat := Id.run do
  let n := 2*d+1
  let interp := interpolation p n
  let forms : Array Mat := Array.ofFn (n := 17) fun i =>
    Array.ofFn (n := n) fun j => weights p d (quad p a b i.val j.val)
  let mut out := Array.emptyWithCapacity (17*rows.size)
  for row in rows do
    let pairs := products p row
    for group in forms do
      let values := group.map (dot p pairs)
      out := out.push (interp.map (dot p values))
  return out

/-- The last axis becomes the first. Five passes restore the original order. -/
def rotate (p : Nat) (mat : Mat) (data : Vec) : Vec := Id.run do
  let mut out := Array.emptyWithCapacity data.size
  for row in mat do
    for i in [0:data.size/17] do
      let mut acc := 0
      for j in [0:17] do
        acc := acc + row[j]! * data[i*17+j]!
      out := out.push (acc % p)
  return out

def coefficients (p a b t : Nat) : Vec := Id.run do
  let base := Array.ofFn (n := 289) fun i => quad p a b (i.val/17) (i.val%17)
  let rows := extend p a b 4 (extend p a b 2 base)
  let forms := Array.ofFn (n := 17) fun i => weights p 8 (quad p a b i.val t)
  let mut out := Array.emptyWithCapacity (17^5)
  for row in rows do
    let pairs := products p row
    for form in forms do
      out := out.push (dot p pairs form)
  let mat := interpolation p 17
  for _ in [0:5] do
    out := rotate p mat out
  return out

def tensor (data : Vec) : WitnessCheck.Tensor := fun x y z u v =>
  data[((((x*17+y)*17+z)*17+u)*17+v)]!

end ICFallDegrees.WitnessTensor
