// Two linked shifts for arbitrarily late finite changes in both registers.
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"
#define SELECTOR_DOUBLE_SHIFT
#include "selector_cap.hpp"

namespace {
constexpr auto cap=select_cap({496611,20000,24.83028,64});
struct DoubleShift : Transfer {
    static constexpr int L=6, D=9, A=1<<L, H=A/2, n=1<<(D-L), S=n+2;
    static constexpr int J=2,Q2=1<<(J-1),B2=Q2+1,slots=4*B2,states=H*S*H*slots;
    static constexpr I scale=1000, discount=995;
    static constexpr float factor=float(discount)/scale;
    const vector<I> w={
        10000000,9650143,9828963,9818069,9881172,9766193,9884818,9762591,
        9942432,9706019,9894489,9753049,9932199,9716019,9892721,9754792,
        9952636,9696068,9839496,9807558,9922999,9725028,9883595,9763799,
        9954562,9694192,9843233,9803835,9926233,9721858,9879812,9767537,
        9983397,9666192,9842914,9804153,9897367,9750212,9888860,9758601,
        9959470,9689414,9873001,9774276,9927451,9720665,9879873,9767477,
        9965819,9683242,9842611,9804455,9909857,9737924,9887767,9759679,
        9958318,9690536,9857668,9789479,9925372,9722702,9874981,9772316};

    explicit DoubleShift(vector<int> grid):Transfer(grid) {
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
            int slot=q%slots,low=q/slots%(H/2),u=q/(slots*H/2)%S,a=q/(slots*H/2)/S;
            int d=slot/2%B2,bit=slot/2/B2,e=d%2,g=e^(slot%2);
            for(int b:{0,1}) {
                int pattern=0;
                for(int v=a+A*b,j=0;j<L;++j,v/=2)
                    pattern=2*pattern+((v^(v/2))&1);
                I den=w[pattern];
                const T* src[2][2][2];
                const Stencil* st[2][2];
                for(int k:{0,1}) for(int i:{0,1}) {
                    int j=(u+i+k)%2;
                    int v=(u-i+j+k)/2+n/2*(a%2);
                    int child=2*low+(g^k);
                    st[k][i]=maps[b][i][j].data();
                    for(int mu:{0,1}) {
                        int P=(d+k)/2+Q2/2*bit;
                        int pair=2*(B2*(b^mu)+(b ? Q2-P : P))+(e^k);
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
                            auto term=[&](int m){
                                auto x=sum[m][0]*L,y=sum[m][1]*R;
                                return majorant(x+y*factor,x*factor+y)*(m==bit?1.f:1.f/factor);
                            };
                            Real y=majorant(term(0),term(1));
                            auto& out=(*trial)[id];
                            out=b ? majorant(out,y)*0.04f : y;
                        } else {
                            auto v=f[id];
                            for(int mu:{0,1}) for(int flip:{0,1}) {
                                // Round the departing product down and arrivals up.
                                I base=bit==mu ? den : den*discount/scale;
                                I right=cap.right(base);
                                Wide rhs=Wide{v.a,v.b,v.c}*(2583*right);
                                I x=flip ? (l*discount+scale-1)/scale : l;
                                I y=flip ? r : (r*discount+scale-1)/scale;
                                Wide lhs=sum[mu][0]*x+sum[mu][1]*y;
#ifdef SELECTOR_MATRIX_TEST
                                compare(a,u,h,slot,b,2*mu+flip,p,lhs,rhs,positive(rhs+lhs*(-104)));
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

    vector<Real> refine(const DoubleShift& coarse,const vector<Real>& f) const {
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
                double peak=0,avg=0,N=0;
                for(size_t i=0;i<size();i+=127) {
                    double x=g[i].a,y=g[i].b,mu=g[i].c;
                    double a=f[i].a,b=f[i].b,c=f[i].c;
                    double d=x*mu-y*y,t=(a*mu+c*x-2*b*y)/d;
                    double e=(a*c-b*b)/d;
                    avg+=12.5*t; N++; peak=max(peak,12.5*(t+sqrt(max(0.,t*t-4*e))));
                }
                cout<<m<<" rays, trial "<<it<<" sampled "<<fixed<<avg/N<<" "<<peak<<endl;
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
        cout<<states<<" states, "<<size()<<" entries, "<<8*size()<<" comparisons below "
            <<cap.numerator<<"/"<<cap.denominator<<endl;
    }
};
}

#ifndef SELECTOR_MATRIX_TEST
int main() {
    DoubleShift coarse({0,180,288,360,432,480,540,617,720});
#ifdef SELECTOR_RANK22
    DoubleShift op(double22_grid());
    if(op.m!=cap.rays)throw logic_error("rank-22 grid");
#else
    DoubleShift op(nodes(cap.rays,false)[0]);
#endif
    vector<Real> g(coarse.size(),Real{1,-0.4384471872f,1});
    coarse.iterate(g,64,false);
    auto f=op.refine(coarse,g);
    vector<Real>().swap(g);
#if defined(SELECTOR_NINETEENTH) || defined(SELECTOR_RANK22)
    op.iterate(f,76,true);
#else
    op.iterate(f,52,true);
#endif
    op.check(f);
}
#endif
