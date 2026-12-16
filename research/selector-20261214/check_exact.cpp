// One table for both signs of the two exact sequences. See tenth_slope.md.
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"
#include "selector_cap.hpp"

namespace {
constexpr auto cap=select_cap({496611,20000,24.83036,64},96);
struct Exact : Transfer {
    static constexpr int L=8, D=10, A=1<<L, H=A/2;
    static constexpr int n=1<<(D-L), S=n+2, states=H*S*H*2;
    template<class T> using Slabs=array<vector<T>,H>;
    const vector<I> w={
        10000000,9644038,9822118,9818694,9874874,9766239,9877726,9763419,
        9933460,9708639,9893099,9748247,9930037,9711986,9893005,9748340,
        9946380,9696028,9832274,9808553,9925199,9716720,9876291,9764837,
        9947512,9694924,9833565,9807265,9926065,9715872,9874231,9766874,
        9968546,9674468,9846881,9794002,9897807,9743610,9888520,9752762,
        9958637,9684094,9862044,9778944,9921529,9720314,9872507,9768580,
        9965463,9677461,9844240,9796630,9901673,9739806,9888615,9752668,
        9957033,9685654,9857915,9783040,9921101,9720733,9869554,9771503,
        9977570,9665718,9821578,9819235,9893775,9747582,9879817,9761353,
        9939292,9702942,9874647,9766463,9932600,9709479,9880493,9760685,
        9963014,9679840,9832834,9807994,9903747,9737767,9873205,9767889,
        9946603,9695810,9847023,9793861,9919498,9722304,9879290,9761874,
        9976818,9666446,9822287,9818525,9895423,9745958,9880304,9760872,
        9944059,9698290,9869243,9771811,9930579,9711456,9878702,9762454,
        9964057,9678826,9833057,9807772,9903120,9738383,9874798,9766314,
        9947561,9694877,9852380,9788536,9919433,9722368,9878207,9762943,
        9991754,9651997,9826147,9814668,9882768,9758438,9882463,9758739,
        9938037,9704168,9884906,9756328,9930476,9711556,9885623,9755620,
        9951551,9690990,9834106,9806725,9917719,9724048,9876423,9764707,
        9948763,9693706,9837566,9803276,9921666,9720180,9873448,9767649,
        9978725,9664599,9837795,9803048,9893998,9747362,9884080,9757143,
        9950381,9692129,9869712,9771346,9922357,9719503,9876816,9764319,
        9964939,9677970,9838441,9802405,9903400,9738108,9885171,9756065,
        9950266,9692241,9854067,9786861,9923110,9718765,9872991,9768102,
        9985302,9658234,9825889,9814927,9886752,9754506,9882525,9758678,
        9940313,9701946,9878698,9762458,9929264,9712742,9881809,9759385,
        9956990,9685696,9832823,9808005,9910966,9730674,9876228,9764899,
        9949064,9693412,9843626,9797241,9920867,9720963,9875363,9765755,
        9979026,9664308,9830172,9810650,9893603,9747750,9880711,9760469,
        9944694,9697671,9871477,9769600,9926808,9715144,9879986,9761185,
        9961968,9680856,9833307,9807522,9903322,9738185,9878811,9762346,
        9947696,9694745,9851781,9789131,9922169,9719687,9874506,9766603};

    explicit Exact(vector<int> grid):Transfer(grid) {
        if(w.size()!=A) throw logic_error("weights");
        for(I x:w) if(x<9500000 || x>10000000) throw logic_error("weight");
    }
    size_t size() const { return size_t(states)*pairs; }
    size_t slab_size() const { return size()/H; }
    size_t pos(int u,int h,int l) const {
        if(u<0 || u>=S || h<0 || h>=H || l<0 || l>=2) throw logic_error("state");
        return size_t((u*H+h)*2+l)*pairs;
    }

    // Parent slabs 2d,2d+1 use only child slabs d,H-1-d.
    // Histories low and low+H/2 differ only in their incoming weights.
    template<class T>
    void pair_step(const Slabs<T>& f,int d,vector<Real>* trial) const {
        constexpr bool pilot=is_same_v<T,Real>;
        using V=conditional_t<pilot,Real,Wide>;
        I failures=0;
        #pragma omp parallel for reduction(+:failures)
        for(int q=0;q<states/H;++q) {
            int l=q%2,low=q/2%(H/2),u=q/H%S,a=2*d+q/H/S;
            for(int b:{0,1}) {
                int pattern=0;
                for(int v=a+A*b,j=0;j<L;++j,v/=2)
                    pattern=2*pattern+((v^(v/2))&1);
                I den=w[pattern],right=cap.right(den);
                const T* src[2][2];
                const Stencil* st[2][2];
                for(int k:{0,1}) for(int i:{0,1}) {
                    int j=(u+i+k)%2;
                    int v=(u-i+j+k)/2+n/2*(a%2);
                    int h=2*low+(l^k);
                    st[k][i]=maps[b][i][j].data();
                    src[k][i]=f[b ? H-1-d : d].data()+pos(b ? S-1-v : v,h,k^b);
                }
                size_t offset=pos(u,low,l);
                for(int p=0;p<pairs;++p) {
                    V sum[2];
                    for(int k:{0,1}) {
                        V t=st[k][0][p](src[k][0])+st[k][1][p](src[k][1]);
                        if(b) swap(t.a,t.c);
                        sum[k]=t.push(k);
                    }
                    for(int h=low;h<H;h+=H/2) {
                        size_t id=offset+size_t(h-low)*2*pairs+p;
                        I x=w[2*h+l],y=w[2*h+(l^1)];
                        if constexpr(pilot) {
                            Real z=sum[0]*(float(x)/den)+sum[1]*(float(y)/den);
                            auto& out=trial[a%2][id];
                            out=b ? majorant(out,z)*0.04f : z;
                        } else {
                            auto v=f[a][id];
                            Wide rhs=Wide{v.a,v.b,v.c}*(2583*right);
                            Wide lhs=sum[0]*x+sum[1]*y;
                            bool ok=positive(rhs+lhs*(-104));
#ifdef SELECTOR_MATRIX_TEST
                            compare(a,u,h,l,b,0,p,lhs,rhs,ok);
#else
                            if(!ok) ++failures;
#endif
                        }
                    }
                }
            }
        }
        if(failures) throw logic_error("exact center comparison");
    }

    Slabs<Real> refine(const Exact& coarse,Slabs<Real>& f) const {
        Slabs<Real> out;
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
        for(int a=0;a<H;++a) {
            out[a].resize(slab_size());
            for(int i=0;i<states/H;++i)
                for(int p=0;p<pairs;++p)
                    out[a][size_t(i)*pairs+p]=map[p](f[a].data()+size_t(i)*coarse.pairs);
            vector<Real>().swap(f[a]);
        }
        return out;
    }

    void iterate(Slabs<Real>& f,int steps,bool final) const {
        array<vector<Real>,2> scratch;
        for(auto& v:scratch) v.resize(slab_size());
        vector<Real> sample((size()+126)/127);
        for(int it=1;it<=steps;++it) {
            if(it%4==0)
                for(size_t i=0;i<size();i+=127)
                    sample[i/127]=f[i/slab_size()][i%slab_size()];
            Slabs<Real> next;
            for(int d=0;d<H/2;++d) {
                pair_step(f,d,scratch.data());
                next[2*d].swap(scratch[0]);
                next[2*d+1].swap(scratch[1]);
                scratch[0].swap(f[d]);
                scratch[1].swap(f[H-1-d]);
            }
            f.swap(next);
            if(it%4==0) {
                double peak=0;
                for(size_t i=0;i<size();i+=127) {
                    auto [x,y,z]=sample[i/127];
                    auto v=f[i/slab_size()][i%slab_size()];
                    double a=v.a,b=v.b,c=v.c;
                    double d=double(x)*z-double(y)*y,t=(a*z+c*x-2*b*y)/d;
                    double e=(a*c-b*b)/d;
                    peak=max(peak,12.5*(t+sqrt(max(0.,t*t-4*e))));
                }
                cout<<m<<" rays, trial "<<it<<" sampled "<<fixed<<peak<<endl;
                if(final && peak<cap.stop) return;
            }
        }
    }

    void check(Slabs<Real>& f) const {
        double top=0;
        for(const auto& slab:f) for(auto v:slab) top=max(top,double(max(v.a,v.c)));
        auto integer=[&](double x) {
            double v=x*unit/top;
            if(!(abs(v)<=unit)) throw logic_error("range");
            return int32_t(v);
        };
        Slabs<Entry> h;
        for(int a=0;a<H;++a) {
            h[a].resize(slab_size());
            for(size_t i=0;i<slab_size();++i) {
                auto t=f[a][i];
                Entry v{integer(t.a),integer(t.b),integer(t.c)};
                if(!positive({v.a,v.b,v.c})) throw logic_error("positivity");
                h[a][i]=v;
            }
            vector<Real>().swap(f[a]);
        }
        for(int d=0;d<H/2;++d) pair_step(h,d,nullptr);
        cout<<states<<" states, "<<size()<<" entries, "<<2*size()
            <<" comparisons below "<<cap.numerator<<"/"<<cap.denominator<<endl;
    }

#ifdef SELECTOR_MATRIX_TEST
    // Import the flattened random eight-ray test.
    void apply(const vector<Entry>& f,vector<Real>*) const {
        if(f.size()!=size()) throw logic_error("sample size");
        Slabs<Entry> h;
        for(int a=0;a<H;++a)
            h[a].assign(f.begin()+a*slab_size(),f.begin()+(a+1)*slab_size());
        for(int d=0;d<H/2;++d) pair_step(h,d,nullptr);
    }
#endif
};
}

#ifndef SELECTOR_MATRIX_TEST
int main() {
    Exact coarse({0,180,288,360,432,480,540,617,720});
    Exact op(nodes(cap.rays,false)[0]);
    Exact::Slabs<Real> g;
    for(auto& slab:g) slab.resize(coarse.slab_size(),Real{1,-0.4384471872f,1});
    coarse.iterate(g,72,false);
    auto f=op.refine(coarse,g);
    op.iterate(f,56,true);
    op.check(f);
}
#endif
