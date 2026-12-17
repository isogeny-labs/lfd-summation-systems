// Upper certificate for sum_t C_m(t)^2. See collision.md.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <stdexcept>
#include <vector>

using Int = std::int64_t;
using Wide = __int128;
using Rays = std::array<int,4>;
struct Term { int index, weight; };
using Edge = std::array<Term,2>;
constexpr Int scale = 1000000000;

int index_of(Rays a) {
    std::sort(a.begin(), a.end());
    int i=a[0], j=a[1], k=a[2], l=a[3];
    return i+j*(j+1)/2+k*(k+1)*(k+2)/6+l*(l+1)*(l+2)*(l+3)/24;
}

Edge locate(int m, int x, int y) {
    if (x+y<0 || (x+y==0 && x<0)) { x=-x; y=-y; }
    int r=std::max(x,y);
    if (r<1 || r>3*m) throw std::logic_error("radius");
    int t=(x>y ? r+y : 3*r-x)*m;
    int i=t/r, v=t%r;
    if (i<0 || i>=4*m) throw std::logic_error("ray");
    return {{{i,r-v},{(i+1)%(4*m),v}}};
}

void check(int m, int steps) {
    if (m<1 || m>12) throw std::logic_error("mesh");
    int n=4*m, size=n*(n+1)*(n+2)*(n+3)/24;
    std::vector<std::array<Edge,2>> images;
    for (int i=0;i<n;++i) {
        int x=i<2*m ? m : 3*m-i, y=i<2*m ? i-m : m;
        images.push_back({locate(m,x,x-2*y), locate(m,y-2*x,y)});
    }
    std::vector<Term> terms;
    std::vector<int> start{0};
    for (int s=1;s<=3;++s)
    for (int l=0;l<n;++l) for (int k=0;k<=l;++k)
    for (int j=0;j<=k;++j) for (int i=0;i<=j;++i) {
        if (index_of({i,j,k,l})+(s-1)*size!=int(start.size())-1)
            throw std::logic_error("packing");
        for (int bits=0;bits<16;++bits) {
            int t=s+__builtin_popcount(bits);
            if (t%2) continue;
            int offset=(t/2-1)*size;
            for (auto a:images[i][bits&1]) if (a.weight)
            for (auto b:images[j][(bits>>1)&1]) if (b.weight)
            for (auto c:images[k][(bits>>2)&1]) if (c.weight)
            for (auto d:images[l][bits>>3]) if (d.weight) {
                int at=offset+index_of({a.index,b.index,c.index,d.index});
                if (at<0 || at>=3*size) throw std::logic_error("child");
                terms.push_back({at,a.weight*b.weight*c.weight*d.weight});
            }
        }
        start.push_back(int(terms.size()));
    }
    std::vector<Int> f(3*size,scale), g(3*size);
    for (int step=0;step<=steps;++step) {
        Int top=0;
        #pragma omp parallel for reduction(max:top)
        for (int i=0;i<3*size;++i) {
            Int sum=0;
            for (int j=start[i];j<start[i+1];++j)
                sum+=terms[j].weight*f[terms[j].index];
            g[i]=sum;
            top=std::max(top,sum);
        }
        if (top<=0) throw std::logic_error("scale");
        if (step<steps)
            for (int i=0;i<3*size;++i) f[i]=Wide(g[i])*scale/top;
    }
    Int worst=0;
    for (int i=0;i<3*size;++i) {
        if (f[i]<=0 || f[i]>scale) throw std::logic_error("candidate");
        Int den=f[i]*m*m*m*m;
        worst=std::max(worst,Int(Wide(g[i])*1000000/den+1));
    }
    if (worst>46484713) throw std::logic_error("upper comparison");
    std::cout<<m<<" "<<3*size<<" inequalities, "<<terms.size()
             <<" terms, strict upper factor "<<worst<<"/1000000"<<std::endl;
}

int main() {
    check(12,48);
}
