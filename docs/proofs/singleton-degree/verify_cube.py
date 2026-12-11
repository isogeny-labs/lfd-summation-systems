"""Integer checks of the scaled height estimates and the variable arc filtration."""
from itertools import combinations, product


def estimates(D):
    r = D.bit_length()
    m = 40+7*r
    q = 1 << m
    scale = 1 << (12+3*r)
    assert q>=256*D*scale and q>=4*scale**2
    assert (scale+1)*(scale+28) <= scale*(scale+32)
    assert 2*13*m*D*32 <= scale and q>=4*D
    B = [0]+[(q//scale-64*i)*q**(i-1) for i in range(1,D+1)]
    assert B[1]>=scale
    powers = sums = 0
    for i in range(1,D+1):
        C = B[i]+1+3*powers
        assert 2*scale*B[i]>=q**i>=scale*B[i]
        assert C<=2*B[i] and 32*C<=q**i
        assert 3*powers+2*C <= 5*B[i]
        assert 1+7*sums <= 64*q**(i-1)
        assert 7*(sums+B[i])*scale <= 14*q**i
        sums += B[i]
        powers += q**i
    for i in range(1,D):
        for j in range(1,D-i+1):
            assert B[i]+q**i//2*B[j] <= B[i+j]
            assert B[i+j]+64*i*q**(i+j-1)==q**i*B[j]
    return D*(D-1)//2


def tower(t):
    D = 1 << t
    m = 40+7*D.bit_length()
    w = t*((8*m+t-1)//t)
    u = w-m
    assert 8*m<=w<9*m and w%t==0
    R = 4*m*D
    Q = D << 128
    p = (Q**4-1)//(Q-1)
    n = p*w
    assert n>4*D*(6*R+3)
    assert n>=2*t+4*(n//64)+6
    assert 258*n <= 258*9*m*4*(2**128)**3*D**3
    for i in {1,2,D//2,D}:
        length = m*i+u+w-1
        assert length <= (i+1)*w-1
        # Worst possible alignment starts at the last position of a block.
        assert 1+(w-1+length-1)//w <= i+2 <= 3*i
    if t in (1,8,64,256):
        print("seed",t,"digit length",m,"block width",w,"degree bits",n.bit_length())


def arcs():
    # Small cyclic geometry. Fix the insertion at zero. Every nonnormal
    # insertion into a normal input meets some old core but can meet two.
    n,m,w = 113,2,16
    u = w-m
    full = (1 << n)-1
    def arc(z,length):
        mask = ((1<<length)-1) << (z%n)
        return (mask | (mask>>n)) & full
    core = {(i,z):arc(z,m*i) for i in range(1,6) for z in range(n)}
    cover = {(i,z):arc(z,m*i+u) for i,z in core}
    ins = (1,0)
    checks=wraps=maxgain=0
    for i in range(1,6):
        for z in range(n):
            first = (i,z)
            if not core[first]&core[ins]:
                continue
            for count in range(min(2,5-i)+1):
                for rest_costs in product(range(1,6-i),repeat=count):
                    if sum(rest_costs)+i>5:
                        continue
                    for sites in combinations(range(n),count):
                        rest = list(zip(rest_costs,sites))
                        old = [first]+rest
                        occupied = 0
                        for v in old:
                            if core[v]&occupied or (v!=first and core[v]&core[ins] and v<first):
                                break
                            occupied |= core[v]
                        else:
                            union = 0
                            for v in old:
                                union |= cover[v]
                            assert (cover[ins]&~union).bit_count()<=m
                            # Fill every allowed new position in the affected
                            # component up to the maximal endpoint extension.
                            enlarged = union | cover[ins]
                            end = 0
                            while enlarged & (1 << end):
                                end += 1
                            assert end<n
                            extended = enlarged | arc(end,2*m)
                            gain = extended.bit_count()-union.bit_count()
                            assert gain<=3*m<w
                            maxgain = max(maxgain,gain)
                            wraps += int(bool(enlarged & (1<<(n-1))))
                            checks += 1
    print("arc cases",checks,"crossing origin",wraps,"maximum covered gain",maxgain)
    # Compare direct overlap with the exact erased-start interval.
    cases = 0
    n = 13*w
    full = (1<<n)-1
    for i in range(1,10):
        for z in range(n):
            frozen = arc(z,m*i+u)
            blocked = {y for y in range(n) if arc(y,w)&frozen}
            expected = {y%n for y in range(z-w+1,z+m*i+u)}
            assert blocked==expected
            assert len({y//w for y in blocked})<=i+2
            if i==1:
                assert all((y//w-z//w)%13 in (0,1,12) for y in blocked)
                assert all(y==z or y%w!=z%w for y in blocked)
            cases += 1
    print("frozen alignments",cases)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("merge checks",sum(estimates(d) for d in list(range(2,65))+[96,128,192,256]))
    for t in range(1,257):
        tower(t)
    arcs()
