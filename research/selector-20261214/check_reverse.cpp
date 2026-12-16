// g++ -O3 -std=c++17 -fopenmp check_reverse.cpp -o /tmp/check_reverse
// OMP_NUM_THREADS=3 /tmp/check_reverse
//
// Reverse carry upper bound for every odd 2-adic unit except +1 and -1.
// All candidate generation and final inequalities use exact integer arithmetic.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Int = std::int64_t;
constexpr Int scale = 100000000;

struct Edge {
    int i[2], w[2];
};

struct Stencil {
    int i[8], w[8];
};

struct Mesh {
    int n, count, size;
    std::array<std::vector<Stencil>,8> maps;

    // Up to overall sign, (x,y) is the weighted sum of adjacent rays
    // divided by n. Use the negative of the first ray at the final seam.
    Edge locate(int x,int y) const {
        if (x+y<0 || (x+y==0 && x<0)) { x=-x; y=-y; }
        int r=std::max(x,y);
        if (r<=0 || r>3*n) throw std::logic_error("radius");
        int t=(x>y ? r+y : 3*r-x)*n;
        int i=t/r, v=t%r;
        if (i<0 || i>=count) throw std::logic_error("ray");
        return {{i,(i+1)%count},{r-v,v}};
    }

    explicit Mesh(int mesh): n(mesh),count(4*n),size(count*count*count) {
        if (n<1 || n>10) throw std::logic_error("mesh");
        std::array<std::vector<Edge>,2> edges;
        for (int i=0;i<count;++i) {
            int x=i<2*n ? n : 3*n-i, y=i<2*n ? i-n : n;
            edges[0].push_back(locate(x,x-2*y));
            edges[1].push_back(locate(-2*x+y,y));
        }
        for (int h=0;h<8;++h) {
            maps[h].reserve(size);
            for (auto x:edges[h&1]) for (auto y:edges[(h>>1)&1])
            for (auto z:edges[h>>2]) {
                Stencil s{};
                for (int a=0;a<8;++a) {
                    int i=a&1,j=(a>>1)&1,k=a>>2;
                    s.i[a]=(x.i[i]*count+y.i[j])*count+z.i[k];
                    s.w[a]=x.w[i]*y.w[j]*z.w[k]*(z.w[0]+z.w[1]);
                }
                maps[h].push_back(s);
            }
        }
    }

    // r=3,5,7 uses the target modulo 8 and lifts it modulo 16.
    // r=0 is a flag for the delayed-bit case, with state 8*s + (t mod 8)
    // as explained in reverse.md.
    void transfer(const std::vector<Int>& F, std::vector<Int>& G, int r) const {
        const bool delayed = r==0;
        const int states = delayed ? 24 : 8;
#ifdef _OPENMP
        #pragma omp parallel for
#endif
        for (int d=0;d<states;++d) {
            Int *g=G.data()+d*size;
            std::fill(g,g+size,0);
            // b is the fourth bit of t or the lift bit of the target.
            for (int b=0;b<2;++b) {
                const Int *src[4];
                const Stencil *st[4];
                int m=0;
                for (int h=0;h<8;++h) {
                    int i=h&1, j=(h>>1)&1, k=h>>2;
                    int D=delayed ? d/8 + d%2 - i+j+k
                                  : (d+8*b-i+j+r*k+16)%16;
                    if (D%2) continue;
                    int dest=delayed ? 8*(D/2)+(d%8)/2+4*b : D/2;
                    if (m>=4 || dest<0 || dest>=states || k!=m/2)
                        throw std::logic_error("transition");
                    src[m]=F.data()+dest*size;
                    st[m++]=maps[h].data();
                }
                if (m!=4) throw std::logic_error("degree");
                for (int p=0;p<size;++p) {
                    Int sum[2]={0,0};
                    for (int j=0;j<4;++j) {
                        const auto& s=st[j][p];
                        for (int a=0;a<8;++a) sum[j/2]+=s.w[a]*src[j][s.i[a]];
                    }
                    Int value=sum[0]+sum[1];
                    if (delayed) {
                        // Maximize over the predicted bit. Clear 39*40.
                        // A departing change multiplies by 40/39.
                        value=(39*value+std::max(sum[0],sum[1]))
                              * (((d%8)/4==b) ? 39 : 40);
                    }
                    g[p]=std::max(g[p],value);
                }
            }
        }
    }

    // With 0<=F<=scale, the four summands before the delay factors
    // are bounded by (3*n)^4*scale each. Even 4*30^4*scale*40^2 < 2^59.
    // Use signed 128-bit arithmetic for rescaling and final comparison.
    bool verify(int r,int steps) const {
        if (r!=0 && r!=3 && r!=5 && r!=7) throw std::logic_error("class");
        std::vector<Int> F(static_cast<size_t>(r==0 ? 24 : 8)*size,scale),G(F.size());
        for (int t=0;t<steps;++t) {
            transfer(F,G,r);
            Int top=*std::max_element(G.begin(),G.end());
            if (top<=0) return false;
            for (auto& v:G) v=Int(__int128(v)*scale/top);
            F.swap(G);
        }
        transfer(F,G,r);
        const Int den=Int(n)*n*n*n*(r==0 ? 39*40 : 1);
        Int ceiling=0;
        for (std::size_t p=0;p<F.size();++p) {
            if (F[p]<scale/20 || __int128(100)*G[p]>=__int128(2506)*den*F[p])
                return false;
            ceiling=std::max(ceiling,Int(__int128(1000000)*G[p]/(den*F[p]))+1);
        }
        std::cout<<"case "<<r<<", "<<F.size()<<" entries, transfer < "
                 <<ceiling<<"/1000000"<<std::endl;
        return true;
    }
};

int main() {
    Mesh mesh(9);
    for (int r:{3,5,7,0}) if (!mesh.verify(r,36)) {
        std::cerr<<"failed case "<<r<<std::endl;
        return 1;
    }
    std::cout<<"R <= 25.06 at all odd units except +/-1\n";
}
