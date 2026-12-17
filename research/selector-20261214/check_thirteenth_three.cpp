// Full branch expansion against shared child implementation at D=9, L=4.
#define SELECTOR_QUADRATIC
#define SELECTOR_SMALL_TEST
#include "check_adaptive.cpp"

int main() {
    const vector<Long> W={
        10000000,9779693,9896844,9881628,9940830,9837904,9935473,9843208,
        9974495,9804700,9920097,9858465,9955657,9823253,9924572,9854020};
    Delayed op(3,1,9,W,8);
    const int U=512;
    if(op.U!=U || op.states!=4608) throw logic_error("size");
    vector<Word> f(4608*U), out(f.size());
    for(size_t i=0;i<f.size();++i) f[i]=Word((i*7919+i*i*17+23)%scale+1);
    op.apply(f.data(),out.data());
    vector<Word> tmp(U),aux(U),pair(U),best(U);
    vector<Long> weighted(U);
    Long checked=0;
    for(int state=0;state<4608;++state) {
        int a=state/(36*8),u=state/8%36,h=state%8;
        fill(best.begin(),best.end(),0);
        for(int b:{0,1}) for(int g:{0,1}) {
            int x=min(u,31),s=u-x,t=x+32*a+512*b;
            int pattern=0;
            for(int n=6;n<=9;++n)
                pattern=2*pattern+(((t>>n)^(t>>(n-1)))&1);
            fill(weighted.begin(),weighted.end(),0);
            for(int k:{0,1}) {
                fill(pair.begin(),pair.end(),0);
                int delta=g^k;
                for(int i:{0,1}) {
                    int j=(s+t%2+i+k)%2;
                    int next_s=(s+t%2-i+j+3*k)/2,next_t=t/2;
                    int child=((next_t/32*36+next_s+next_t%32)*8+(2*h+delta)%8);
                    if(child<0 || child>=4608) throw logic_error("carry");
                    op.term(f.data()+child*U,pair.data(),tmp.data(),aux.data(),i,j,k);
                }
                for(int x=0;x<U;++x) weighted[x]+=W[2*h+delta]*pair[x];
            }
            for(int x=0;x<U;++x)
                best[x]=max(best[x],Word((weighted[x]+W[pattern]-1)/W[pattern]));
        }
        for(int x=0;x<U;++x) {
            if(best[x]!=out[state*U+x]) throw logic_error("expanded value");
            ++checked;
        }
    }
    cout<<checked<<" integer maxima at 3 matched"<<endl;
}
