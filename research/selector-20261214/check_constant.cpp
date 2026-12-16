// Test the constant low-bit prediction after a weight change.
// See linked_obstruction.md. The high prediction z remains free.
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"

namespace {
constexpr int constant_states=3*32*4; // u,h,(e,l)
constexpr I denominator=10000000;

I weight(const Transfer& op,int pattern) {
    I w=op.w.at(pattern);
    return pattern%2 ? 999*w/1000 : w;
}

template<class T>
void step(const Transfer& op,const vector<T>& f,vector<Real>* trial) {
    constexpr bool pilot=is_same_v<T,Real>;
    using V=conditional_t<pilot,Real,Wide>;
    I failures=0;
    #pragma omp parallel for reduction(+:failures)
    for(int s=0;s<constant_states;++s) {
        int u=s/128,h=s/4%32,e=s/2%2,l=s%2;
        const T* src[2][2][2];
        const Stencil* maps[2][2];
        I w[2];
        for(int k:{0,1}) {
            int pattern=2*h+(k^e^l);
            w[k]=weight(op,pattern);
            for(int i:{0,1}) {
                int j=(u+i+k)%2,v=(u-i+j+k)/2;
                maps[i][k]=op.maps[0][i][j].data();
                for(int z:{0,1}) {
                    int slot=2*(z^(e&k))+(e^k);
                    size_t pos=op.pos(0,v,pattern%32,slot);
                    if(pos+op.pairs>f.size()) throw logic_error("child state");
                    src[z][i][k]=f.data()+pos;
                }
            }
        }
        for(int p=0;p<op.pairs;++p) {
            int id=s*op.pairs+p;
            V sum[2]{};
            for(int z:{0,1}) for(int k:{0,1}) {
                auto t=maps[0][k][p](src[z][0][k])+maps[1][k][p](src[z][1][k]);
                sum[z]=sum[z]+t.push(k)*w[k];
            }
            if constexpr(pilot) {
                (*trial)[id]=majorant(sum[0],sum[1])*(0.04f/denominator);
            } else {
                constexpr I right=denominator*248301*104/(10000*2583);
                auto v=f[id];
                Wide rhs=Wide{v.a,v.b,v.c}*(2583*right);
                for(auto image:sum)
                    if(!positive(rhs+image*(-104))) ++failures;
            }
        }
    }
    if(failures) throw logic_error("constant prediction comparison");
}
}

int main() {
    Transfer op(nodes(96,false)[0]);
    if(weight(op,0)!=denominator) throw logic_error("weight");
    vector<Real> f(constant_states*op.pairs,Real{1,-0.4384471872f,1}),g(f);
    for(int j=0;j<64;++j) {
        step(op,f,&g);
        f.swap(g);
    }
    double top=0;
    for(auto v:f) top=max(top,double(max(v.a,v.c)));
    auto integer=[&](double x) {
        double r=x*unit/top;
        if(!(abs(r)<=unit)) throw logic_error("range");
        return int32_t(r);
    };
    vector<Entry> h;
    h.reserve(f.size());
    for(auto v:f) {
        Entry t{integer(v.a),integer(v.b),integer(v.c)};
        if(!positive({t.a,t.b,t.c})) throw logic_error("positivity");
        h.push_back(t);
    }
    step(op,h,nullptr);
    cout<<2*h.size()<<" constant-prediction comparisons below 248301/10000"<<endl;
}
