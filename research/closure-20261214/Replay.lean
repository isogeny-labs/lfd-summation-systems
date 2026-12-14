import ICFallDegrees.WitnessCheck
open ICFallDegrees.WitnessCheck

/-- The exporter writes a dense 17^5 array of little-endian 32-bit residues. -/
def tensor (raw : ByteArray) : Tensor := fun x y z u v =>
  let i := 4 * ((((x*17+y)*17+z)*17+u)*17+v)
  raw[i]!.toNat + raw[i+1]!.toNat * 256 + raw[i+2]!.toNat * 65536 +
    raw[i+3]!.toNat * 16777216

def readRows (p : Nat) (csv : String) : Except String (List Shift × List Shift) := do
  let header :: lines := csv.trim.splitOn "\n" | throw "empty input"
  unless header == "index,first,second" do throw "bad header"
  let mut a := []
  let mut b := []
  let mut next := 0
  for line in lines do
    let [some i, some x, some y] := (line.splitOn ",").map String.toNat?
      | throw "invalid CSV row"
    unless next ≤ i ∧ i < 3375 ∧ x < p ∧ y < p ∧ x+y > 0 do
      throw "invalid shift or residue"
    next := i+1
    let mk := fun c => Shift.mk ⟨i/225%15,by omega⟩ ⟨i/15%15,by omega⟩ ⟨i%15,by omega⟩ c
    if x > 0 then a := mk x :: a
    if y > 0 then b := mk y :: b
  return (a,b)

def main (args : List String) : IO UInt32 := do
  let [field, path, input] := args | throw (IO.userError "expected p tensor.bin witnesses.csv")
  let some p := field.toNat? | throw (IO.userError "bad modulus")
  unless p > 1 do throw (IO.userError "bad modulus")
  let raw ← IO.FS.readBinFile path
  unless raw.size == 4*17^5 do throw (IO.userError "bad tensor length")
  let .ok (a,b) := readRows p (← IO.FS.readFile input)
    | throw (IO.userError "bad certificate")
  let f := tensor raw
  unless check (convolution p f a) false && check (convolution p f b) true do
    IO.eprintln "coefficient check failed"
    return 1
  IO.println s!"verified {input} ({a.length}, {b.length})"
  return 0
