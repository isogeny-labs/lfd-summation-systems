// g++ -O3 -std=c++17 -fopenmp check_delayed.cpp -o /tmp/check_delayed
// OMP_NUM_THREADS=2 /tmp/check_delayed
//
// Delayed differences r=1+2^c w with c>=5 and w odd.
// The table uses a square mesh and a potential on four consecutive bits.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

namespace {
using Int = std::int64_t;
using Table = std::vector<Int>;
constexpr int m=12, rays=4*m, cube=rays*rays*rays, states=4*8*4;
constexpr Int scale=10000000;
constexpr Int weight[8]={10000,9704,9861,9841,9930,9773,9910,9792};

struct Edge { int i,j,u,v; };
using Maps = std::array<std::array<Edge,rays>,2>;

Maps build(bool squared) {
    Maps result{};
    for (int bit=0;bit<2;++bit) for (int i=0;i<rays;++i) {
        int a=i<2*m ? m : 3*m-i, b=i<2*m ? i-m : m;
        int x=bit ? b-2*a : a, y=bit ? b : a-2*b;
        if (x+y<0 || (x+y==0 && x<0)) { x=-x; y=-y; }
        int r=std::max(x,y);
        if (r<=0 || r>3*m) throw std::logic_error("radius");
        int t=(x>y ? r+y : 3*r-x)*m;
        int k=t/r, v=t%r, f=squared ? r : 1;
        if (k<0 || k>=rays) throw std::logic_error("ray");
        result[bit][i]={k,(k+1)%rays,(r-v)*f,v*f};
    }
    return result;
}

// Apply one axis of the mesh interpolation after clearing m (or m^2).
void project(const Int* src, Int* dst, const std::array<Edge,rays>& map, int stride) {
    for (int start=0;start<cube;start+=stride*rays) for (int i=0;i<rays;++i) {
        auto [a,b,u,v]=map[i];
        for (int p=start;p<start+stride;++p)
            dst[p+i*stride]=u*src[p+a*stride]+v*src[p+b*stride];
    }
}

int index(int u,int a,int h) {
    return ((a*4+u)*4+h)*cube;
}

// Return an integer upper bound on m^4 B F. The two choices of h with the
// same low bit share all child tables. Only their potential factors differ.
void transfer(const Table& F, Table& G) {
    static const auto linear=build(false), quadratic=build(true);
#ifdef _OPENMP
    #pragma omp parallel for
#endif
    for (int pair=0;pair<states/2;++pair) {
        int u=(pair/2)%4, a=pair/8, low=pair%2;
        Table Z(cube), Y(cube), sums(4*cube);
        for (int b=0;b<2;++b) {
            int a1=a/2+4*b;
            // Outgoing window changes, newest first.
            int bits=a+8*b;
            int old=4*((bits^(bits>>1))&1)+2*(((bits^(bits>>1))>>1)&1)
                   + (((bits^(bits>>1))>>2)&1);
            std::fill(sums.begin(),sums.end(),0);
            for (int k=0;k<2;++k) for (int delta=0;delta<2;++delta) {
                // delta=k xor g is the newly appended change bit.
                Int* acc=sums.data()+(2*k+delta)*cube;
                for (int i=0;i<2;++i) {
                    int j=(u+i+k)%2;
                    int u1=(u-i+j+k)/2+a%2;
                    const Int* src=F.data()+index(u1,a1,2*low+delta);
                    project(src,Z.data(),quadratic[k],1);
                    project(Z.data(),Y.data(),linear[j],rays);
                    for (int x=0;x<rays;++x) {
                        auto [l,r,v,w]=linear[i][x];
                        for (int p=0;p<rays*rays;++p)
                            acc[x*rays*rays+p]+=v*Y[l*rays*rays+p]+w*Y[r*rays*rays+p];
                    }
                }
            }
            for (int h=low;h<4;h+=2) {
                Int* out=G.data()+index(u,a,h);
                Int A=weight[2*h], C=weight[2*h+1], den=weight[old];
                for (int p=0;p<cube;++p) {
                    Int g0=A*sums[p]+C*sums[p+3*cube];
                    Int g1=C*sums[p+cube]+A*sums[p+2*cube];
                    Int v=(std::max(g0,g1)+den-1)/den;
                    out[p]=b ? std::max(out[p],v) : v;
                }
            }
        }
    }
}
}

int main() {
    // For 0 <= F <= scale, a sum over the four triples including potential
    // factors and the ceiling increment is at most
    // 4*36^4*10^7*10^4+10^4 < 2^60. The rescaling and test use __int128.
    Table F(states*cube,scale),G(F.size());
    for (int t=0;t<36;++t) {
        transfer(F,G);
        Int top=*std::max_element(G.begin(),G.end());
        if (top<=0) return 1;
        for (auto& x:G) x=Int(__int128(x)*scale/top);
        F.swap(G);
    }
    transfer(F,G);
    Int ceiling=0;
    for (std::size_t p=0;p<F.size();++p) {
        Int den=F[p]*m*m*m*m;
        if (F[p]<=0 || __int128(100)*G[p]>=__int128(2495)*den) return 1;
        ceiling=std::max(ceiling,Int(__int128(1000000)*G[p]/den)+1);
    }
    std::cout<<F.size()<<" entries, minimum "<<*std::min_element(F.begin(),F.end())
             <<", transfer < "<<ceiling<<"/1000000\n";
}
