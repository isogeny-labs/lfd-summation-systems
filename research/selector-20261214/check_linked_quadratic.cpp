// A quadratic majorant for the last delayed family at 1. See eighth_slope.md.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

namespace {
using I=int64_t;
constexpr I unit=40000000;

template<class T> struct Matrix {
    T a,b,c;
    Matrix operator+(Matrix m) const { return {a+m.a,b+m.b,c+m.c}; }
    Matrix operator*(T k) const { return {a*k,b*k,c*k}; }
    Matrix push(int k) const {
        return k ? Matrix{4*a,-2*(a+b),a+2*b+c} : Matrix{a+2*b+c,-2*(b+c),4*c};
    }
};
using Real=Matrix<float>;
using Entry=Matrix<int32_t>;
using Wide=Matrix<I>;

bool positive(Wide m) {
    return m.a>0 && __int128(m.a)*m.c>__int128(m.b)*m.b;
}

// Generate a candidate using the positive part of the difference
// in a fixed metric. Verification bypasses this operation completely.
Real majorant(Real a,Real b) {
    float x=a.a-b.a,y=a.b-b.b,z=a.c-b.c,d=x*z-y*y;
    if(d>=0) return x+z>=0 ? a : b;
    constexpr float r=-0.4384471872f;
    float s=(x+z-2*r*y)/(1-r*r);
    float gap=sqrt(s*s-4*d/(1-r*r));
    float lo=(s-gap)/2,w=(s+gap)/(2*gap);
    return b+Real{x-lo,y-lo*r,z-lo}*w;
}

int tri(int x,int y) {
    if(x>y) swap(x,y);
    return y*(y+1)/2+x;
}

struct Stencil {
    int ll,lr,rl,rr;
    I u,v,s,t;
    float a,b,c,d;
    Stencil(Edge x,Edge y):ll(tri(x.l,y.l)),lr(tri(x.l,y.r)),
        rl(tri(x.r,y.l)),rr(tri(x.r,y.r)),u(x.u),v(x.v),s(y.u),t(y.v) {
        float U=float(u)/Q,V=float(v)/Q,S=float(s)/Q,T=float(t)/Q;
        a=U*S; b=U*T; c=V*S; d=V*T;
    }
    Real operator()(const Real* f) const {
        return f[ll]*a+f[lr]*b+f[rl]*c+f[rr]*d;
    }
    template<class T>
    static Wide blend(Matrix<T> x,Matrix<T> y,I l,I r) {
        // Truncate signed entries towards zero. A shift by 2I dominates
        // the error, including in the mixed entry.
        return {(l*x.a+r*y.a)/I(Q)+2,(l*x.b+r*y.b)/I(Q),(l*x.c+r*y.c)/I(Q)+2};
    }
    Wide operator()(const Entry* f) const {
        return blend(blend(f[ll],f[lr],s,t),blend(f[rl],f[rr],s,t),u,v);
    }
};

#ifdef SELECTOR_MATRIX_TEST
void compare(int a,int u,int h,int slot,int b,int z,int p,Wide lhs,Wide rhs,bool pass);
#endif

struct Transfer {
    static constexpr int D=10, n=1<<(D-6), S=n+2, states=32*S*32*4;
    const vector<I> w={
        10000000,9649456,9828623,9817709,9880936,9765731,9884589,9762122,
        9942317,9705440,9894279,9752561,9932064,9715459,9892508,9754307,
        9952542,9695469,9839178,9807177,9922845,9724485,9883363,9763332,
        9954471,9693590,9842922,9803447,9926086,9721310,9879573,9767078,
        9983364,9665536,9842603,9803765,9897163,9749719,9888638,9758124,
        9959389,9688803,9872748,9773830,9927307,9720115,9879635,9767017,
        9965750,9682619,9842298,9804068,9909677,9737407,9887544,9759204,
        9958235,9689926,9857385,9789063,9925223,9722155,9874733,9771865};
    // Tighten only the right side of the integer comparison for rank nine.
    bool ninth;
    I right_weight(I den) const {
        return ninth ? den*496727*104/(20000*2583) : den;
    }
    vector<int> ticks;
    int m,pairs;
    vector<Stencil> maps[2][2][2];

    explicit Transfer(vector<int> grid,bool tighter=false):ninth(tighter),ticks(grid),m(2*(int(grid.size())-1)),pairs(m*(m+1)/2) {
        if(w.size()!=64) throw logic_error("weights");
        for(I a:w) if(a<9500000 || a>10000000) throw logic_error("weight");
        auto left=build(ticks,0,false),right=build(ticks,1,false);
        for(int b:{0,1}) for(int i:{0,1}) for(int j:{0,1}) {
            auto lookup=[&](int bit,int x) {
                Edge e=(bit ? right : left).at(x);
                if(b) { e.l=(m-e.l)%m; e.r=(m-e.r)%m; }
                return e;
            };
            for(int y=0;y<m;++y) for(int x=0;x<=y;++x)
                maps[b][i][j].emplace_back(lookup(i,x),lookup(1-j,y));
        }
        for(int i=m/2-1;i>=0;--i) ticks.push_back(1440-ticks[i]);
    }

    size_t pos(int a,int u,int h,int slot) const {
        if(a<0 || a>=32 || u<0 || u>=S || h<0 || h>=32 || slot<0 || slot>=4)
            throw logic_error("state");
        return size_t(((a*S+u)*32+h)*4+slot)*pairs;
    }
    size_t size() const { return size_t(states)*pairs; }

    // Two values of h share the same children. Each fixed b,z gives
    // one sum and a separate matrix inequality at every stored entry.
    template<class T>
    void apply(const vector<T>& f, vector<Real>* trial) const {
        constexpr bool pilot=is_same_v<T,Real>;
        using V=conditional_t<pilot,Real,Wide>;
        I failures=0;
        #pragma omp parallel for reduction(+:failures)
        for(int q=0;q<states/2;++q) {
            int slot=q%4,low=q/4%16,u=q/64%S,a=q/64/S;
            int e=slot/2,g=e^(slot%2);
            for(int b:{0,1}) {
                int pattern=0;
                for(int v=a+64*b,j=0;j<6;++j,v/=2)
                    pattern=2*pattern+((v^(v/2))&1);
                I den=w[pattern],right=right_weight(den);
                const T* src[2][2][2];
                const Stencil* st[2][2];
                for(int k:{0,1}) for(int i:{0,1}) {
                    int j=(u+i+k)%2;
                    int v=(u-i+j+k)/2+n/2*(a%2);
                    int child=2*low+(g^k);
                    st[k][i]=maps[b][i][j].data();
                    for(int z:{0,1}) {
                        int pair=2*(z^(e&k))+(e^k);
                        size_t off=b ? pos(31-a/2,S-1-v,child,pair^1) : pos(a/2,v,child,pair);
                        src[z][k][i]=f.data()+off;
                    }
                }
                size_t offset=pos(a,u,low,slot);
                for(int p=0;p<pairs;++p) {
                    V sum[2][2];
                    for(int z:{0,1}) for(int k:{0,1}) {
                        V t=st[k][0][p](src[z][k][0])+st[k][1][p](src[z][k][1]);
                        if(b) swap(t.a,t.c);
                        sum[z][k]=t.push(k);
                    }
                    for(int h=low;h<32;h+=16) {
                        size_t id=offset+static_cast<size_t>(h-low)*4*pairs+p;
                        I l=w[2*h+g],r=w[2*h+(g^1)];
                        if constexpr(pilot) {
                            float L=float(l)/den,R=float(r)/den;
                            Real y=majorant(sum[0][0]*L+sum[0][1]*R,sum[1][0]*L+sum[1][1]*R);
                            auto& out=(*trial)[id];
                            out=b ? majorant(out,y)*0.04f : y;
                        } else {
                            auto v=f[id];
                            Wide rhs=Wide{v.a,v.b,v.c}*(2583*right);
                            for(int z:{0,1}) {
                                Wide lhs=sum[z][0]*l+sum[z][1]*r;
#ifdef SELECTOR_MATRIX_TEST
                                compare(a,u,h,slot,b,z,p,lhs,rhs,positive(rhs+lhs*(-104)));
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

    vector<Real> refine(const Transfer& coarse,const vector<Real>& f) const {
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
                    double x=g[i].a,y=g[i].b,z=g[i].c;
                    double a=f[i].a,b=f[i].b,c=f[i].c;
                    double d=x*z-y*y,t=(a*z+c*x-2*b*y)/d;
                    double e=(a*c-b*b)/d;
                    peak=max(peak,12.5*(t+sqrt(max(0.,t*t-4*e))));
                }
                cout<<m<<" rays, trial "<<it<<" sampled "<<fixed<<peak<<endl;
                if(final && peak<24.83627) return;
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
            <<(ninth ? "496727/20000" : "2583/104")<<endl;
    }
};
}

#if !defined(SELECTOR_MATRIX_TEST) && !defined(SELECTOR_CONSTANT)
int main(int argc,char** argv) {
    bool ninth=argc==2 && string(argv[1])=="--ninth";
    if(argc!=1 && !ninth) throw logic_error("use no arguments or --ninth");
    Transfer coarse({0,180,288,360,432,480,540,617,720});
    vector<Real> g(coarse.size(),Real{1,-0.4384471872f,1});
    coarse.iterate(g,72,false);
    Transfer op(nodes(96,false)[0],ninth);
    auto f=op.refine(coarse,g);
    vector<Real>().swap(g);
    op.iterate(f,56,true);
    op.check(f);
}
#endif
