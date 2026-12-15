// Integer upper bounds for the open octave. See second_slope.md.
// g++ -O3 -std=c++17 -fopenmp check_second.cpp -o /tmp/check_second
// OMP_NUM_THREADS=3 /tmp/check_second
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <utility>
#include <vector>

using Int=std::int64_t;
using Wide=__int128;
using Table=std::vector<Int>;
using Ray=std::pair<int,int>;
constexpr Int scale=10000000;

static int det(Ray x, Ray y) { return x.first*y.second-x.second*y.first; }

struct Edge { int l,r,u,v; };

// Independent version of the mesh bound in reverse.md. Use determinants
// on the full square and apply the three one-dimensional maps separately.
struct Mesh {
    int m,M,size;
    std::array<std::array<std::vector<Edge>,2>,3> edges;

    explicit Mesh(int radius):m(radius),M(4*m),size(M*M*M) {
        if (m<1 || m>20) throw std::logic_error("mesh");
        std::vector<Ray> rays;
        for (int t=-m;t<m;++t) rays.emplace_back(m,t);
        for (int t=m;t>-m;--t) rays.emplace_back(t,m);
        for (int i=0;i<M;++i) rays.emplace_back(-rays[i].first,-rays[i].second);
        for (int bit=0;bit<2;++bit) for (int i=0;i<M;++i) {
            auto [x,y]=rays[i];
            Ray p=bit ? Ray{y-2*x,y} : Ray{x,x-2*y};
            bool found=false;
            for (int j=0;j<2*M;++j) {
                Ray a=rays[j], b=rays[(j+1)%(2*M)];
                int u=det(p,b), v=det(a,p);
                if (u<=0 || v<0) continue;
                if (found || det(a,b)!=m || u+v>3*m ||
                    u*a.first+v*b.first!=m*p.first ||
                    u*a.second+v*b.second!=m*p.second)
                    throw std::logic_error("ray decomposition");
                found=true;
                for (int axis=0;axis<3;++axis) {
                    int factor=axis==2 ? u+v : 1;
                    edges[axis][bit].push_back({j%M,(j+1)%M,u*factor,v*factor});
                }
            }
            if (!found) throw std::logic_error("missing ray");
        }
    }

    void project(const Int* src, Int* dst, int axis, int bit) const {
        int step=axis==0 ? M*M : axis==1 ? M : 1;
        for (int block=0;block<size;block+=M*step) for (int i=0;i<M;++i) {
            auto [l,r,u,v]=edges[axis][bit][i];
            for (int p=block;p<block+step;++p)
                dst[p+i*step]=u*src[p+l*step]+v*src[p+r*step];
        }
    }

    // modulus=0 designates deviations from 3 at bit c>=5.
    // For that case m=12 and 4*36^4*scale*200^2 < 2^62.
    // Ordinary lifts cost at most 4*60^4*scale < 2^49.
    void transfer(const Table& f, Table& g, int modulus, int r) const {
        const bool delayed=modulus==0;
        int states=delayed ? 24 : modulus/2;
#ifdef _OPENMP
        #pragma omp parallel for
#endif
        for (int d=0;d<states;++d) {
            Table t(size),u(size),left(size),right(size);
            Int* out=g.data()+size*d;
            std::fill(out,out+size,0);
            for (int b=0;b<2;++b) {
                int lift=delayed ? d/2 : d+b*states;
                std::fill(left.begin(),left.end(),0);
                std::fill(right.begin(),right.end(),0);
                for (int i=0;i<2;++i) for (int k=0;k<2;++k) {
                    int j=(lift+i+k)%2;
                    int delta=lift-i+j+r*k;
                    int next=delayed ? 2*(delta/2+4*(d%2))+b
                                     : ((modulus+delta)%modulus)/2;
                    if (delta%2 || next<0 || next>=states)
                        throw std::logic_error("transition");
                    project(f.data()+size*next,t.data(),2,k);
                    project(t.data(),u.data(),1,j);
                    project(u.data(),t.data(),0,i);
                    auto& sum=k ? right : left;
                    for (int p=0;p<size;++p) sum[p]+=t[p];
                }
                for (int p=0;p<size;++p) {
                    Int value=left[p]+right[p];
                    if (delayed) {
                        // Integer numerator for alpha=197/200.
                        value=(197*value+3*std::max(left[p],right[p]))
                              * (d%2==b ? 197 : 200);
                    }
                    out[p]=std::max(out[p],value);
                }
            }
        }
    }

    void verify(int modulus,int r,int steps=26) const {
        bool delayed=modulus==0;
        if (delayed) {
            if (m!=12 || r!=3) throw std::logic_error("delay");
        } else if (modulus<4 || modulus>512 || (modulus&(modulus-1)) ||
            r<=0 || r>=modulus/2 || r%2!=1) throw std::logic_error("class");
        Table f(size*(delayed ? 24 : modulus/2),scale),g(f.size());
        for (int n=0;n<steps;++n) {
            transfer(f,g,modulus,r);
            Int top=*std::max_element(g.begin(),g.end());
            if (top<=0) throw std::logic_error("zero iterate");
            for (auto& v:g) v=Int(Wide(v)*scale/top);
            g.swap(f);
        }
        transfer(f,g,modulus,r);
        Int ceiling=0;
        for (std::size_t p=0;p<f.size();++p) {
            if (f[p]<=0) throw std::logic_error("zero candidate");
            Int den=f[p]*m*m*m*m*(delayed ? 197*200 : 1);
            ceiling=std::max(ceiling,Int(Wide(1000000)*g[p]/den)+1);
        }
        if (delayed) std::cout<<"delayed 3";
        else std::cout<<"r = +/-"<<r<<" mod "<<modulus;
        std::cout<<", mesh "<<m
                 <<", upper "<<ceiling<<"/1000000"<<std::endl;
        if (ceiling>24950000) throw std::logic_error("upper test failed");
    }
};

int main() {
    Mesh standard(9);
    standard.verify(16,7);
    standard.verify(32,13);
    standard.verify(32,15);
    standard.verify(64,11);
    standard.verify(64,29);
    standard.verify(64,31);
    Mesh(12).verify(64,21);
    Mesh(15).verify(32,5);
    Mesh(12).verify(0,3,24);
}
