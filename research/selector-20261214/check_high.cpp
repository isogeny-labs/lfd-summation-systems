// A longer window for w congruent to 2^depth +/- 1 modulo 2^(depth+1).
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"

namespace {
#ifdef SELECTOR_MATRIX_TEST
void compare_high(int depth,int a,int u,int h,int slot,int b,int mu,int p,Wide lhs,Wide rhs,bool pass);
#endif

#if defined(SELECTOR_NINETEENTH) || defined(SELECTOR_RANK22)
const vector<int> grid13={0,133,180,265,307,360,401,447,480,519,540,595,638,720};
const vector<int> grid5={0,180,240,288,360,411,432,480,540,576,617,720};
#endif

// By default W is the normalized multiplier for the original high-bit tests.
// Split 5 mod 8 at depth three and 5 mod 16 at depth four.
template<int depth, int W=(1<<depth)+1>
struct High : Transfer {
    static_assert(depth>=3 && depth<=6);
    static constexpr int R=1<<depth, slots=2*R;
    static constexpr int L=5, D=8, A=1<<L, H=A/2, n=1<<(D-L), S=n+2;
    static constexpr int states=H*S*H*slots;
    static constexpr bool lift=W!=R+1;
    static_assert(!lift || (depth==3 && (W==5 || W==13)) ||
                  (depth==4 && (W==5 || W==21)));
#ifdef SELECTOR_RANK22
    static constexpr I numerator=lift ? 248152 : 496611;
#elif defined(SELECTOR_NINETEENTH)
    static constexpr I numerator=lift ? 248162 : 496611;
#elif defined(SELECTOR_EIGHTEENTH)
    static constexpr I numerator=lift ? 248169 : 496611;
#else
    static constexpr I numerator=lift ? 248212 : 496611;
#endif
    static constexpr I denominator=lift ? 10000 : 20000;
    const vector<I> w={
        10000000,9666192,9844111,9819263,9897486,9766310,9895056,9768708,
        9959219,9705774,9891954,9771772,9938078,9726420,9894513,9769245,
        9967503,9697707,9849233,9814157,9924668,9739562,9893898,9769853,
        9964715,9700420,9858635,9804797,9934053,9730361,9885606,9778047};

    explicit High(vector<int> grid):Transfer(grid) {
        if(w.size()!=A) throw logic_error("weights");
        for(I a:w) if(a<9500000 || a>10000000) throw logic_error("weight");
    }
    size_t pos(int a,int u,int h,int slot) const {
        if(a<0 || a>=H || u<0 || u>=S || h<0 || h>=H || slot<0 || slot>=slots)
            throw logic_error("state");
        return size_t(((a*S+u)*H+h)*slots+slot)*pairs;
    }
    size_t size() const { return size_t(states)*pairs; }

    // Two values of h share the same children. Each fixed b,mu gives
    // one sum and a separate matrix inequality at every stored entry.
    template<class T>
    void apply(const vector<T>& f, vector<Real>* trial) const {
        constexpr bool pilot=is_same_v<T,Real>;
        using V=conditional_t<pilot,Real,Wide>;
        I failures=0;
        #pragma omp parallel for reduction(+:failures)
        for(int q=0;q<states/2;++q) {
            int slot=q%slots,low=q/slots%(H/2),u=q/(R*H)%S,a=q/(R*H)/S;
            int p0=slot/2,e=slot/2%2,g=e^(slot%2);
            for(int b:{0,1}) {
                int pattern=0;
                for(int v=a+A*b,j=0;j<L;++j,v/=2)
                    pattern=2*pattern+((v^(v/2))&1);
                I den=w[pattern],right=den*numerator*104/(denominator*2583);
                const T* src[2][2][2];
                const Stencil* st[2][2];
                for(int k:{0,1}) for(int i:{0,1}) {
                    int j=(u+i+k)%2;
                    int v=(u-i+j+k)/2+n/2*(a%2);
                    int child=2*low+(g^k);
                    st[k][i]=maps[b][i][j].data();
                    for(int mu:{0,1}) {
                        int P=(p0+R*mu+W*k)/2%R;
                        int pair=2*(b ? (R+W-1-P)%R : P)+(e^k);
                        size_t off=b ? pos(H-1-a/2,S-1-v,child,pair^1) : pos(a/2,v,child,pair);
                        src[mu][k][i]=f.data()+off;
                    }
                }
                size_t offset=pos(a,u,low,slot);
                for(int p=0;p<pairs;++p) {
                    V sum[2][2];
                    for(int mu:{0,1}) for(int k:{0,1}) {
                        V t=st[k][0][p](src[mu][k][0])+st[k][1][p](src[mu][k][1]);
                        if(b) swap(t.a,t.c);
                        sum[mu][k]=t.push(k);
                    }
                    for(int h=low;h<H;h+=H/2) {
                        size_t id=offset+static_cast<size_t>(h-low)*slots*pairs+p;
                        I l=w[2*h+g],r=w[2*h+(g^1)];
                        if constexpr(pilot) {
                            float L=float(l)/den,R=float(r)/den;
                            Real y=majorant(sum[0][0]*L+sum[0][1]*R,sum[1][0]*L+sum[1][1]*R);
                            auto& out=(*trial)[id];
                            out=b ? majorant(out,y)*0.04f : y;
                        } else {
                            auto v=f[id];
                            Wide rhs=Wide{v.a,v.b,v.c}*(2583*right);
                            for(int mu:{0,1}) {
                                Wide lhs=sum[mu][0]*l+sum[mu][1]*r;
#ifdef SELECTOR_MATRIX_TEST
                                compare_high(depth,a,u,h,slot,b,mu,p,lhs,rhs,positive(rhs+lhs*(-104)));
#else
                                if(!positive(rhs+lhs*(-104))) ++failures;
#endif
                            }
                        }
                    }
                }
            }
        }
        if(failures) throw logic_error("matrix upper bound");
    }

    void check(int steps=lift ? 56 : 40) const {
        vector<Real> f(size(),Real{1,-0.4384471872f,1});
        {
            vector<Real> g(size());
            for(int i=0;i<steps;++i) {
                apply(f,&g);
                g.swap(f);
                if(lift && i%8==7) {
                    double peak=0;
                    for(size_t j=0;j<size();j+=127) {
                        double x=g[j].a,y=g[j].b,z=g[j].c;
                        double a=f[j].a,b=f[j].b,c=f[j].c;
                        double d=x*z-y*y,t=(a*z+c*x-2*b*y)/d;
                        double e=(a*c-b*b)/d;
                        peak=max(peak,12.5*(t+sqrt(max(0.,t*t-4*e))));
                    }
                    cout<<W<<" trial "<<i+1<<" sampled "<<fixed<<peak<<endl;
                }
            }
        }
        double top=0;
        for(auto t:f) top=max(top,double(max(t.a,t.c)));
        auto integer=[&](double a) {
            double v=a*unit/top;
            if(!(abs(v)<=unit)) throw logic_error("range");
            return int32_t(v);
        };
        vector<Entry> h(size());
        for(size_t i=0;i<size();++i) {
            Entry v{integer(f[i].a),integer(f[i].b),integer(f[i].c)};
            if(!positive({v.a,v.b,v.c})) throw logic_error("positivity");
            h[i]=v;
        }
        vector<Real>().swap(f);
        apply(h,nullptr);
        cout<<depth<<" high bits, "<<states<<" states, "<<size()<<" entries, "<<4*size()<<" comparisons below "
            <<numerator<<"/"<<denominator<<endl;
    }
};
}

#ifndef SELECTOR_MATRIX_TEST
int main(int argc,char** argv) {
    if(argc!=2) throw logic_error("expected high-bit count");
    vector<int> grid={0,180,288,360,432,480,540,617,720};
    string arg=argv[1];
    if(arg=="3") High<3>(grid).check();
    else if(arg=="4") High<4>(grid).check();
    else if(arg=="5") High<5>(grid).check();
    else if(arg=="6") High<6>(grid).check();
    else if(arg=="lift5") High<3,5>(nodes(96,false)[0]).check();
#if defined(SELECTOR_NINETEENTH) || defined(SELECTOR_RANK22)
    else if(arg=="lift13") High<3,13>(grid13).check(40);
    else if(arg=="lift5mod32") High<4,5>(grid5).check(32);
#else
    else if(arg=="lift13") High<3,13>(nodes(48,false)[0]).check();
    else if(arg=="lift5mod32") High<4,5>(nodes(36,false)[0]).check();
#endif
#ifdef SELECTOR_RANK22
    else if(arg=="lift21mod32") High<4,21>(nodes(64,false)[0]).check(52);
#else
    else if(arg=="lift21mod32") High<4,21>(nodes(48,false)[0]).check();
#endif
    else throw logic_error("expected 3 through 6, lift5, lift13, lift5mod32 or lift21mod32");
}
#endif
