#!/usr/bin/env python3
"""ell=5, second pass: deg f = 12 (2g+2) genus-5 hyperelliptic over F_2,
deg h <= 6, with correct points at infinity.  Together with brute_ell5.py
(deg f = 11) this covers genus-5 hyperelliptic curves with a rational point
at infinity in a standard model.  Target N_1..N_6 = (3,5,9,17,88,65)."""
import brute_ell5 as B

TARGET = {1:3,2:5,3:9,4:17,5:88,6:65}

def inf_count(hc, fc, k):
    # leading coeff of h at x^6, of f at x^12
    h_lead = hc[6] if len(hc) > 6 else 0
    f_lead = fc[12] if len(fc) > 12 else 0
    if h_lead == 0:
        # w^2 = f_lead : exactly one root (Frobenius), for any k, if f_lead!=0;
        # if f_lead==0 the point is a cusp-like single point too -> 1
        return 1
    else:
        h2 = B.gfmul(h_lead, h_lead, k)
        inv = B.pow_inv(h2, k)
        return 2 if B.trace(B.gfmul(f_lead, inv, k), k) == 0 else 0

def counts(hc, fc):
    out = {}
    for k in range(1,7):
        out[k] = B.affine_count(hc, fc, k) + inf_count(hc, fc, k)
    return out

def main():
    print("ell=5 deg-12 pass: scanning y^2+h y=f, deg f=12, deg h<=6 ...")
    hits=0; nscanned=0
    for hbits in range(1<<7):                     # h coeffs c0..c6
        hc=[(hbits>>i)&1 for i in range(7)]
        for fbits in range(1<<12):                # f coeffs c0..c11, c12=1
            fc=[(fbits>>i)&1 for i in range(12)]+[1]
            nscanned+=1
            if B.affine_count(hc,fc,1)+inf_count(hc,fc,1)!=TARGET[1]:
                continue
            ok=True; cs={1:TARGET[1]}
            for k in range(2,7):
                v=B.affine_count(hc,fc,k)+inf_count(hc,fc,k)
                cs[k]=v
                if v!=TARGET[k]: ok=False; break
            if ok:
                hits+=1; print("  HIT:",hc,fc,cs)
    print(f"scanned {nscanned} pairs; hits: {hits}")
    if hits==0:
        print("NO deg-12 genus-5 hyperelliptic curve over F_2 has the target zeta either.")
    print("DONE")

if __name__=="__main__":
    main()
