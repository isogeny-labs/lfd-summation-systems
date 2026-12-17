"""Use python verify.py --quick for all checks except the large matrices."""
from pathlib import Path
import subprocess,sys
from search import generate,span
from sample import roots,save
from bounds import dimensions,cap_bound
from crosscheck import count_by_first,alternate

expected=[(22715,3149,0),(52007,3293,0),(55751,3437,0),(59207,3437,0)]
def main():
    if not __debug__:raise RuntimeError('Run without -O')
    U,b,p=next(generate(18))
    assert (p,b)==(68719476789,408474349)
    assert len(set(span(U)))==1<<18
    assert list(roots(U,b,p))==[(0,1,0)]
    assert count_by_first(U,b,p)==[(1,1)]
    assert dimensions(U,b,p)==(18,35)
    assert cap_bound(18,35)==17
    assert list(map(int, Path('basis.txt').read_text().split()))==U
    print('Both fiber counts verified. Unique diagonal root:',U[0],flush=True)
    for name,inputs in [('18',(U,b,p)),('18b',alternate())]:
        txt=Path('rows'+name+'.txt')
        old=txt.read_bytes()
        save(name,*inputs)
        assert old==txt.read_bytes()
        if '--quick' in sys.argv:continue
        with txt.open() as f:
            log=subprocess.check_output(['./cap','4'],stdin=f,text=True)
        assert [tuple(map(int,line.split()[3:])) for line in log.splitlines()]==expected
        print(name,log,flush=True)
if __name__=='__main__':main()
