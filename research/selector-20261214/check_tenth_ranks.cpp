// Exact finite rankings at depths 12 and 16. See tenth_slope.md.
// g++ -std=c++17 -O3 -march=native check_tenth_ranks.cpp -o /tmp/ranks10
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <cstdlib>
#include <iomanip>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <utility>
#include <vector>

namespace {
using U = std::uint64_t;
using Wide = __uint128_t;
using Pair = std::pair<int,int>;

void require(bool ok) {
    if (!ok) throw std::logic_error("finite ranking check failed");
}

struct Matrix { int a,b,c,d; };
struct Masses {
    std::vector<Wide> values;
    Wide denominator;
};

Masses compute(int depth, bool entry, const std::vector<Pair>& pairs) {
    require(depth==12 || depth==16);
    int N=1<<depth;
    // Prepend a high digit to each existing suffix. Each digit matrix
    // has induced 1-norm 2. Thus each final column has 1-norm <= N,
    // and the recurrence fits in signed 32 bits at these depths.
    std::vector<Matrix> products(N);
    products[0]={1,0,0,1};
    for (int len=1; len<N; len*=2) {
        for (int i=0; i<len; ++i) {
            auto [a,b,c,d]=products[i];
            products[i]={a,b,a-2*c,b-2*d};
            products[i+len]={c-2*a,d-2*b,c,d};
        }
    }

    std::vector<U> w(2*N), u(N), corr(N);
    U W=0, V=0;
    for (int i=0; i<N; ++i) {
        auto [a,b,c,d]=products[i];
        U x=std::abs(a)+std::abs(c), y=std::abs(b)+std::abs(d);
        require(x<=U(N) && y<=U(N));
        U linear=entry ? x+y : std::max(x,y);
        U quad=entry ? 1LL*a*a+1LL*b*b+1LL*c*c+1LL*d*d : linear*linear;
        require(linear<=2U*N && quad<=2ULL*N*N);
        w[i]=w[i+N]=linear;
        u[i]=quad;
        W+=linear;
        V+=quad;
    }

    // Direct cyclic dot products. Each sum is <= 4 N^3 <= 2^50.
    for (int h=0; h<=N/2; ++h) {
        U total=0;
        for (int i=0; i<N; ++i) total+=w[i]*w[i+h];
        corr[h]=corr[(N-h)%N]=total;
    }
    require(std::accumulate(corr.begin(),corr.end(),Wide(0))==Wide(W)*W);

    // W <= 2 N^2 and V <= 2 N^3. Both the denominator (<= 8 N^7)
    // and each numerator (<= 8 N^6) fit in unsigned 128 bits.
    Masses out{{},Wide(W)*W*V};
    for (auto [p,q]:pairs) {
        // K=q*t, I-J=p*t enumerates each K once because q is odd.
        // p*t and q*t are below 2^24.
        Wide mass=0;
        for (int t=0; t<N; ++t)
            mass+=Wide(u[(q*t)&(N-1)])*corr[(p*t)&(N-1)];
        require(mass>0 && mass<=out.denominator);
        out.values.push_back(mass);
    }
    return out;
}

// Compare nonnegative a/b and c/d with positive b,d. Cross products
// could exceed 128 bits. Each reciprocal step reverses the comparison
// and strictly decreases the denominators.
int compare(Wide a, Wide b, Wide c, Wide d) {
    int sign=1;
    while (true) {
        if (a/b != c/d) return a/b > c/d ? sign : -sign;
        a%=b;
        c%=d;
        if (!a || !c) return a ? sign : c ? -sign : 0;
        std::swap(a,b);
        std::swap(c,d);
        sign=-sign;
    }
}

void rank(bool entry, const std::vector<Pair>& pairs) {
    Masses lo=compute(12,entry,pairs), hi=compute(16,entry,pairs);
    // The factors from normalizing each depth are common to all pairs.
    auto cmp=[&](int i,int j) {
        return compare(hi.values[i],lo.values[i],hi.values[j],lo.values[j]);
    };
    std::vector<int> order(pairs.size());
    std::iota(order.begin(),order.end(),0);
    std::sort(order.begin(),order.end(),[&](int i,int j){return cmp(i,j)>0;});

    // At depth 16, distinct reduced pairs cannot be congruent with
    // equal sign (the cross difference has magnitude below 65536).
    // Opposite signs can give the same mass at both depths by evenness
    // of the correlation. Check that these account for every tie.
    int ties=0;
    for (int k=1; k<int(order.size()); ++k) {
        int i=order[k-1], j=order[k];
        int result=cmp(i,j);
        require(result>=0);
        if (!result) {
            auto [p,q]=pairs[i];
            auto [r,s]=pairs[j];
            require(k>17 && p*s+q*r==65536);
            ++ties;
        }
    }
    require(ties==1232);
    std::cout<<(entry ? "entry" : "column")<<", "<<pairs.size()
             <<" pairs, "<<pairs.size()-ties<<" distinct scores\n";

    const std::array<Pair,17> expected_entry{{
        {1,1},{3,1},{5,1},{11,1},{21,1},{15,1},{17,1},{255,1},
        {127,129},{43,1},{1,255},{7,1},{129,127},{63,1},{65,1},{85,1},{9,1}}};
    const std::array<Pair,17> expected_column{{
        {1,1},{3,1},{5,1},{11,1},{21,1},{15,1},{17,1},{43,1},
        {7,1},{65,1},{9,1},{63,1},{1,255},{129,127},{255,1},{127,129},{85,1}}};
    const auto& expected=entry ? expected_entry : expected_column;
    for (int k=0; k<int(expected.size()); ++k) {
        int i=order[k];
        require(pairs[i]==expected[k]);
        auto [p,q]=pairs[i];
        std::cout<<k+1<<"  "<<p<<'/'<<q;
        while (p<q) p*=2;
        while (p>=2*q) q*=2;
        // Floating point is used only to display the finite exponent.
        long double ratio=static_cast<long double>(hi.values[i])/lo.values[i]
                         *lo.denominator/hi.denominator;
        std::cout<<"  "<<p<<'/'<<q<<"  "<<std::fixed<<std::setprecision(10)
                 <<-std::log2(ratio)/4<<'\n';
    }
}
}

int main() {
    std::vector<Pair> pairs;
    for (int p=1; p<=255; p+=2)
        for (int q=1; q<=255; q+=2)
            if (std::gcd(p,q)==1) pairs.emplace_back(p,q);
    require(pairs.size()==13231);
    for (bool entry:{true,false}) rank(entry,pairs);
}
