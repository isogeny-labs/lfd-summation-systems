// Extra high bit for odd w congruent to 3 or 5 modulo 8.
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"
#include "selector_cap.hpp"

namespace {
#ifdef SELECTOR_THIRTEENTH
constexpr auto cap=select_cap({248301,10000,24.82994,64},96);
#else
constexpr auto cap=select_cap({248301,10000,24.82994,64});
#endif
struct Extra : Transfer {
    static constexpr int L=6, D=9, A=1<<L, H=A/2, n=1<<(D-L), S=n+2;
    static constexpr int states=H*S*H*8;
    const vector<I> w={
        10000000,9650143,9828963,9818069,9881172,9766193,9884818,9762591,
        9942432,9706019,9894489,9753049,9932199,9716019,9892721,9754792,
        9952636,9696068,9839496,9807558,9922999,9725028,9883595,9763799,
        9954562,9694192,9843233,9803835,9926233,9721858,9879812,9767537,
        9983397,9666192,9842914,9804153,9897367,9750212,9888860,9758601,
        9959470,9689414,9873001,9774276,9927451,9720665,9879873,9767477,
        9965819,9683242,9842611,9804455,9909857,9737924,9887767,9759679,
        9958318,9690536,9857668,9789479,9925372,9722702,9874981,9772316};

    explicit Extra(vector<int> grid):Transfer(grid) {
        if(w.size()!=A) throw logic_error("weights");
        for(I a:w) if(a<9500000 || a>10000000) throw logic_error("weight");
    }
    size_t pos(int a,int u,int h,int slot) const {
        if(a<0 || a>=H || u<0 || u>=S || h<0 || h>=H || slot<0 || slot>=8)
            throw logic_error("state");
        return size_t(((a*S+u)*H+h)*8+slot)*pairs;
    }
    size_t size() const { return size_t(states)*pairs; }

    // Two values of h share the same children. Each fixed b,lambda gives
    // one sum and a separate matrix inequality at every stored entry.
    template<class T>
    void apply(const vector<T>& f, vector<Real>* trial) const {
        constexpr bool pilot=is_same_v<T,Real>;
        using V=conditional_t<pilot,Real,Wide>;
        I failures=0;
        #pragma omp parallel for reduction(+:failures)
        for(int q=0;q<states/2;++q) {
            int slot=q%8,low=q/8%(H/2),u=q/(4*H)%S,a=q/(4*H)/S;
            int z=slot/4,e=slot/2%2,g=e^(slot%2);
            for(int b:{0,1}) {
                int pattern=0;
                for(int v=a+A*b,j=0;j<L;++j,v/=2)
                    pattern=2*pattern+((v^(v/2))&1);
                I den=w[pattern],right=cap.right(den);
                const T* src[2][2][2];
                const Stencil* st[2][2];
                for(int k:{0,1}) for(int i:{0,1}) {
                    int j=(u+i+k)%2;
                    int v=(u-i+j+k)/2+n/2*(a%2);
                    int child=2*low+(g^k);
                    st[k][i]=maps[b][i][j].data();
                    for(int lambda:{0,1}) {
                        int E=z^(e&k), Z=lambda^(k&(1^(e&z)));
                        // Complement the child if b=1, including Z -> Z xor E.
                        int pair=4*(Z^(b&E))+2*E+(e^k);
                        size_t off=b ? pos(H-1-a/2,S-1-v,child,pair^1) : pos(a/2,v,child,pair);
                        src[lambda][k][i]=f.data()+off;
                    }
                }
                size_t offset=pos(a,u,low,slot);
                for(int p=0;p<pairs;++p) {
                    V sum[2][2];
                    for(int lambda:{0,1}) for(int k:{0,1}) {
                        V t=st[k][0][p](src[lambda][k][0])+st[k][1][p](src[lambda][k][1]);
                        if(b) swap(t.a,t.c);
                        sum[lambda][k]=t.push(k);
                    }
                    for(int h=low;h<H;h+=H/2) {
                        size_t id=offset+static_cast<size_t>(h-low)*8*pairs+p;
                        I l=w[2*h+g],r=w[2*h+(g^1)];
                        if constexpr(pilot) {
                            float L=float(l)/den,R=float(r)/den;
                            Real y=majorant(sum[0][0]*L+sum[0][1]*R,sum[1][0]*L+sum[1][1]*R);
                            auto& out=(*trial)[id];
                            out=b ? majorant(out,y)*0.04f : y;
                        } else {
                            auto v=f[id];
                            Wide rhs=Wide{v.a,v.b,v.c}*(2583*right);
                            for(int lambda:{0,1}) {
                                Wide lhs=sum[lambda][0]*l+sum[lambda][1]*r;
#ifdef SELECTOR_MATRIX_TEST
                                compare(a,u,h,slot,b,lambda,p,lhs,rhs,positive(rhs+lhs*(-104)));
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

    vector<Real> refine(const Extra& coarse,const vector<Real>& f) const {
        vector<Real> out(size());
        vector<Edge> edges;
        for(int i=0;i<m;++i) {
            int j=int(upper_bound(coarse.ticks.begin(),coarse.ticks.end(),ticks[i])-coarse.ticks.begin())-1;
            int d=coarse.ticks[j+1]-coarse.ticks[j];
            auto v=Long((double(ticks[i]-coarse.ticks[j])/d)*Q);
            edges.push_back({j,(j+1)%coarse.m,Q-v,v});
        }
        vector<Stencil> map;
        for(int y=0;y<m;++y) for(int x=0;x<=y;++x)
            map.emplace_back(edges[x],edges[y]);
        #pragma omp parallel for
        for(int i=0;i<states;++i)
            for(int p=0;p<pairs;++p)
                out[size_t(i)*pairs+p]=map[p](f.data()+size_t(i)*coarse.pairs);
        return out;
    }

    void iterate(vector<Real>& f,int steps,bool final) const {
        vector<Real> g(size());
        for(int it=1;it<=steps;++it) {
            apply(f,&g);
            f.swap(g);
            if(it%4==0) {
                double peak=0;
                for(size_t i=0;i<size();i+=127) {
                    double x=g[i].a,y=g[i].b,lambda=g[i].c;
                    double a=f[i].a,b=f[i].b,c=f[i].c;
                    double d=x*lambda-y*y,t=(a*lambda+c*x-2*b*y)/d;
                    double e=(a*c-b*b)/d;
                    peak=max(peak,12.5*(t+sqrt(max(0.,t*t-4*e))));
                }
                cout<<m<<" rays, trial "<<it<<" sampled "<<fixed<<peak<<endl;
                if(final && peak<cap.stop) return;
            }
        }
    }

    void check(vector<Real>& f) const {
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
        cout<<states<<" states, "<<size()<<" entries, "<<4*size()<<" comparisons below "
            <<cap.numerator<<"/"<<cap.denominator<<endl;
    }
};
}

#ifndef SELECTOR_MATRIX_TEST
int main() {
    Extra coarse({0,180,288,360,432,480,540,617,720});
    Extra op(nodes(cap.rays,false)[0]);
    vector<Real> g(coarse.size(),Real{1,-0.4384471872f,1});
    coarse.iterate(g,64,false);
    auto f=op.refine(coarse,g);
    vector<Real>().swap(g);
    op.iterate(f,48,true);
    op.check(f);
}
#endif
