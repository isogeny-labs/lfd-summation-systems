// Local signed differences at depth 12, all seven- or eight-bit words and both twists.
// Reuse the cycle verifier's variable numerator and fixed-point kernels.
#include <limits>
static_assert(std::numeric_limits<double>::radix==2 && std::numeric_limits<double>::digits>=53);
#define SELECTOR_CYCLE
#define main signed_main
#include "check_signed_difference.cpp"
#undef main
namespace {
// Keep separate caches at the two endpoints. At each layer the two
// possible child indices are consecutive, hence have distinct residues.
struct Slot{Level level;int tag=99;};
struct Engine{
    Slot slots[13][3];
    const Level& eval(int d,int x){
        if(d<0)return h[x+1];
        Slot& slot=slots[d][(1-x)%3];
        if(slot.tag==x)return slot.level;
        const Level* child[2][2];
        for(int k:{0,1})for(int i:{0,1}){
            int a=x+1+k-i;
            child[k][i]=&eval(d-1,(a-(a&1))/2);
        }
        if(d>0)for(int k:{0,1})for(int i:{0,1}){
            int a=x+1+k-i,y=(a-(a&1))/2;
            require(slots[d-1][(1-y)%3].tag==y);
        }
        auto& out=slot.level;
        out.resize(pairs);
        for(int r=0;r<pairs;r++){
            Form p,q;
            branch(p,child[0],r,(x+1)&1,0);
            branch(q,child[1],r,x&1,1);
            auto t=d?nullptr:&h[x+1][r];
            combine(out[r].a,p.a,q.a,t?&t->a:nullptr);
            combine(out[r].b,p.b,q.b,t?&t->b:nullptr);
            combine(out[r].c,p.c,q.c,t?&t->c:nullptr);
        }
        slot.tag=x;
        return out;
    }
} eng[2];
#ifdef SELECTOR_DELAY21
constexpr int width=256;
#else
constexpr int width=128;
#endif
constexpr int low=24810000,high=24824000,span=high-low;
alignas(64) double coef[144][width];
void prep(const char* words){
    for(I sign:signs)require(sign==1 || sign==-1);
    ifstream in(words);
    for(int q=0;q<width;++q){
        I total=0;
        for(int j=0;j<144;++j){
            I a;
            require(bool(in>>a) && a>=-(1<<25) && a<=(1<<25));
            total+=abs(a); coef[j][q]=double(a);
        }
        require(total<=4*(1<<25));
    }
    in>>ws;require(in.eof());
}
using Row=array<I,width>;
// Integer dot products, exact in binary64. The sum of absolute
// products is at most 2^52. Return traces in units of 2^-48.
void dots(const Matrix& mat,Row& plus,Row& minus){
    alignas(64) double r[2][width]={};
    I total=0;
    for(int i=0;i<n;++i){
        int b=signs[i]<0;
        for(int j=0;j<n;++j){
            I val=mat.a[i][j]/(I(1)<<27);
            require(abs(val)<(1<<25));
            total+=abs(val);
            const double* u=coef[i*n+j];
            double* out=r[b];
            #pragma omp simd
            for(int q=0;q<width;++q)out[q]+=double(val)*u[q];
        }
    }
    require(total<(1<<28));
    for(int q=0;q<width;++q){
        plus[q]=I(r[0][q]+r[1][q])/256;
        minus[q]=I(r[0][q]-r[1][q])/256;
    }
}

void verify(int x){
    cycleDen=25000000;
    cycleCap=low;
    auto& a=eng[0].eval(12,x);
    cycleCap=high;
    auto& b=eng[1].eval(12,x);
    Row offset{};
    for(int r=0;r<pairs;++r){
        Row z[2][3][2];
        for(int l=0;l<2;++l){
            auto& f=l?b[r]:a[r];
            dots(f.a,z[l][0][0],z[l][0][1]);
            dots(f.b,z[l][1][0],z[l][1][1]);
            dots(f.c,z[l][2][0],z[l][2][1]);
        }
        for(int e=0;e<2;e++)for(int q=0;q<width;++q){
            // The true difference is affine in the rate. The diagonal
            // correction pays for both errors in each row of a 2x2 form.
            auto passes=[&](I t){
                auto blend=[&](int j){return (span-t)*z[0][j][e][q]+t*z[1][j][e][q];};
                constexpr I cost=2LL*span*(1<<21);
                I u=blend(0)-cost,v=blend(1),w=blend(2)-cost;
                return u>0 && W(u)*w>W(v)*v;
            };
            I& t=offset[q];
            if(passes(t))continue;
            // Keep a passing upper endpoint. Earlier rows stay certified
            // at any larger cap by positivity of the exact parent.
            I upper=span;
            require(passes(upper));
            while(upper-t>1){
                I mid=(upper+t)/2;
                if(passes(mid))upper=mid;
                else t=mid;
            }
            t=upper;
        }
    }
    cout<<x;
    for(I t:offset)cout<<" "<<low+t;
    cout<<endl;
}
}
int main(int argc,char** argv){
    require(argc==5);
    load(argv[1]);
    prep(argv[2]);
    int lo=stoi(argv[3]),hi=stoi(argv[4]);
    require(-4096<=lo && lo<=hi && hi<=1);
    for(int x=lo;x<=hi;++x)verify(x);
    cerr<<"range "<<lo<<" "<<hi<<" verified "<<I(hi-lo+1)*pairs*2*width<<endl;
}
