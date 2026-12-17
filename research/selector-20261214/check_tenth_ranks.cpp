// Exact finite rankings at depths 12 and 16. See the tenth through nineteenth comparisons.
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
#include <string>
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

    std::vector<U> w(static_cast<size_t>(2)*N), u(N), corr(N);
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
        // p*t and q*t are below 2^31 even when p,q reach 32767.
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

// With p,q up to 511, multiple reduced ratios can represent the
// same multiplier modulo 65536, with either sign. Such ratios give
// identical masses at both depths because correlation is even.
// Check the converse inside each equal-score group, including all
// nonadjacent pairs. Indices are stable in lexicographic pair order.
void extended(bool entry, const std::vector<Pair>& pairs, const std::vector<int>& order,
              const Masses& lo, const Masses& hi) {
    // First pair and multiplicity at each distinct finite score.
    struct Group { Pair first; int size; };
    const std::array<Group,18> expected_entry{{
        {{1,1},1},{{3,1},1},{{5,1},1},{{11,1},1},{{21,1},1},{{15,1},1},
        {{17,1},1},{{1,257},4},{{127,129},3},{{43,1},1},{{1,255},4},{{7,1},1},
        {{127,383},3},{{63,1},1},{{65,1},1},{{57,505},8},{{85,1},1},{{9,1},1}}};
    const std::array<Group,18> expected_column{{
        {{1,1},1},{{3,1},1},{{5,1},1},{{11,1},1},{{21,1},1},{{15,1},1},
        {{17,1},1},{{43,1},1},{{7,1},1},{{65,1},1},{{57,505},8},{{9,1},1},
        {{63,1},1},{{1,255},4},{{127,383},3},{{1,257},4},{{127,129},3},{{85,1},1}}};
    const auto& expected=entry ? expected_entry : expected_column;
    int groups=0;
    U same=0, opposite=0;
    std::array<int,9> sizes{};
    std::cout<<(entry ? "entry" : "column")<<", "<<pairs.size()<<" pairs\n";
    for (int start=0; start<int(order.size()); ) {
        int i=order[start], end=start+1;
        while (end<int(order.size())) {
            int j=order[end];
            int result=compare(hi.values[i],lo.values[i],hi.values[j],lo.values[j]);
            require(result>=0);
            if (result>0) break;
            ++end;
        }
        int size=end-start;
        require(size<=8);
        ++sizes[size];
        for (int j=start; j<end; ++j) {
            auto [p,q]=pairs[order[j]];
            for (int k=start; k<j; ++k) {
                auto [r,s]=pairs[order[k]];
                bool plus=(p*s-q*r)%65536==0;
                bool minus=(p*s+q*r)%65536==0;
                require(plus!=minus);
                same+=plus;
                opposite+=minus;
            }
        }
        if (groups<int(expected.size())) {
            require(pairs[i]==expected[groups].first && size==expected[groups].size);
            long double ratio=static_cast<long double>(hi.values[i])/lo.values[i]
                             *lo.denominator/hi.denominator;
            std::cout<<"distinct "<<groups+1<<", positions "<<start+1<<"-"<<end
                     <<", "<<std::fixed<<std::setprecision(10)<<-std::log2(ratio)/4;
            for (int j=start; j<end; ++j) {
                auto [p,q]=pairs[order[j]];
                std::cout<<"  "<<p<<'/'<<q;
            }
            std::cout<<'\n';
        }
        ++groups;
        start=end;
    }
    require(groups==15441 && same==32152 && opposite==45100);
    require(sizes==std::array<int,9>{0,1893,782,4348,6090,1802,382,128,16});
    std::cout<<groups<<" distinct scores, tied pairs "<<same<<" same sign, "
             <<opposite<<" opposite signs\n";
}

void rank(bool entry, const std::vector<Pair>& pairs, bool eleventh) {
    Masses lo=compute(12,entry,pairs), hi=compute(16,entry,pairs);
    // The factors from normalizing each depth are common to all pairs.
    auto cmp=[&](int i,int j) {
        return compare(hi.values[i],lo.values[i],hi.values[j],lo.values[j]);
    };
    std::vector<int> order(pairs.size());
    std::iota(order.begin(),order.end(),0);
    std::stable_sort(order.begin(),order.end(),[&](int i,int j){return cmp(i,j)>0;});
    if (eleventh) return extended(entry,pairs,order,lo,hi);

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

// Cache by signed residue at depth 16. A match also holds at depth
// 12. Since correlation is even, either sign gives the same mass.
void cached_ranks(const std::vector<Pair>& pairs, int limit) {
    bool larger=limit==2047, extended=limit==4095;
    if (limit==16385) require(pairs.size()==54409185U);
    else if (limit==16383) require(pairs.size()==54396641U);
    else if (limit==8191) require(pairs.size()==13600523U);
    else require(pairs.size()==(extended ? 3398953U : larger ? 850105U : 212447U));
    std::vector<int> inverse(limit+1), lookup(32768,-1), classes;
    classes.reserve(pairs.size());
    for (int q=1; q<=limit; q+=2) {
        // Lift the inverse one bit at a time. If bit b is set in
        // q*x, adding b to x toggles this bit since q is odd.
        int x=1;
        for (int b=2; b<65536; b*=2)
            if ((q*x)&b) x+=b;
        require((x*q)%65536==1);
        inverse[q]=x;
    }
    std::vector<Pair> representatives;
    for (auto [p,q]:pairs) {
        int t=p*inverse[q]%65536;
        int& label=lookup[std::min(t,65536-t)];
        if (label<0) {
            label=int(representatives.size());
            representatives.emplace_back(p,q);
        }
        classes.push_back(label);
    }

    if (limit>=8191) {
        // Check the orientation by cross multiplication against the first
        // representative. Accumulate the new ties as each pair arrives.
        std::vector<std::array<U,2>> counts(representatives.size());
        U same=0, opposite=0;
        for (size_t i=0; i<pairs.size(); ++i) {
            int label=classes[i];
            auto [p,q]=pairs[i];
            auto [r,s]=representatives[label];
            bool plus=(p*s-q*r)%65536==0;
            bool minus=(p*s+q*r)%65536==0;
            require(plus!=minus);
            auto& group=counts[label];
            same+=group[minus];
            opposite+=group[plus];
            ++group[minus];
        }
        if (limit==16385) {
            require(counts.size()==16384);
            require(same==45177488013ULL && opposite==45172330688ULL);
        } else if (limit==16383) {
            require(counts.size()==16383 && lookup[32767]==-1);
            require(same==45156690288ULL && opposite==45151501376ULL);
        } else require(counts.size()==16379 && same==2823203202ULL && opposite==2823297508ULL);
        if (limit>8191) std::cout<<pairs.size()<<" pairs\n";
        std::cout<<counts.size()<<" classes, "<<same<<" same and "<<opposite<<" opposite ties\n";
        for (bool entry:{true,false}) {
            auto lo=compute(12,entry,representatives);
            auto hi=compute(16,entry,representatives);
            std::vector<int> order(counts.size());
            std::iota(order.begin(),order.end(),0);
            auto cmp=[&](int a,int b) {
                return compare(hi.values[a],lo.values[a],hi.values[b],lo.values[b]);
            };
            std::sort(order.begin(),order.end(),[&](int i,int j){return cmp(i,j)>0;});
            const std::array<int,3> predicted=entry ? std::array<int,3>{32753,17,32751}
                                                       : std::array<int,3>{8189,21,32747};
            for (size_t j=0; j<order.size(); ++j) {
                int i=order[j];
                if (j) require(cmp(order[j-1],i)>0);
                auto [p,q]=representatives[i];
                int r=p*inverse[q]%65536;
                auto [a,b]=counts[i];
                if (r>32768) {r=65536-r; std::swap(a,b);}
                // Three of the four new classes enter above this block.
                // The last missing residue then enters at rank two.
                const size_t start=limit==8191 ? 15 : limit==16383 ? 18 : 19;
                if (j>=start && j<start+3) require(r==predicted[j-start]);
                if (limit==8191) require(a+b<=1638 && ((a+b==1638)==(r==19661 || r==32763)));
                else if (limit==16383) {
                    require(a+b<=5461 && ((a+b==5461)==(r==10923 || r==32765)));
                    if (r==129) require(j+1==(entry ? 59 : 77));
                    if (r==1023) require(j+1==(entry ? 39 : 50));
                    if (r==1025) require(j+1==(entry ? 43 : 48));
                }
                else {
                    require(a+b<=5462 && ((a+b==5462)==(r==10923 || r==32765)));
                    if (j==1) require(r==32767 && a==2 && b==0);
                    if (j==18) require(r==(entry ? 16381 : 24579));
                }
                if (j<24 || r==13 || r==31 || r==33 || r==85 || r==127 || r==129
                        || r==255 || r==257 || (limit==16383 && (r==1023 || r==1025))
                        || a+b>=5461 || (a+b==1638 && limit==8191))
                    std::cout<<(entry ? "entry " : "column ")<<j+1<<" "<<r<<" "<<a<<" "<<b<<'\n';
            }
        }
        return;
    }
    require(representatives.size()==(extended ? 16365U : larger ? 16315U : 16135U));
    std::vector<int> expected_entry{
        1,3,5,11,21,15,17,255,32513,43,257,32725,7,32511,63,65,32705,32703,85,1023};
    std::vector<int> expected_column{
        1,3,5,11,21,15,17,43,32725,7,65,32703,9,63,32705,257,32511,255,32513,85};
    if (larger) {
        expected_entry={1,3,5,11,21,32747,15,17,32751,255,32513,43,257,32725,7,32511,
                        63,65,32705,32703,85,1023,9,31745};
        expected_column={1,3,5,11,21,32747,15,17,32751,43,32725,7,8197,24571,8187,
                         24581,65,32703,9,63,32705,257,32511,255};
    }
    if (extended) {
        expected_entry={1,3,5,11,32757,21,32747,15,32753,17,32751,8195,24573,8189,24579,
                        255,32513,43,257,32725,7,32511,63,65};
        expected_column={1,3,5,11,32757,24573,8195,24579,8189,21,32747,15,32753,17,32751,
                         43,32725,7,16389,16379,8197,24571,8187,24581};
    }
    for (bool entry:{true,false}) {
        const auto& expected=entry ? expected_entry : expected_column;
        const auto lo=compute(12,entry,representatives);
        const auto hi=compute(16,entry,representatives);
        auto cmp=[&](int i,int j) {
            int a=classes[i],b=classes[j];
            return compare(hi.values[a],lo.values[a],hi.values[b],lo.values[b]);
        };
        std::vector<int> order(pairs.size());
        std::iota(order.begin(),order.end(),0);
        std::stable_sort(order.begin(),order.end(),[&](int i,int j){return cmp(i,j)>0;});

        U same=0, opposite=0;
        std::vector<int> sizes(extended ? 456 : larger ? 121 : 32);
        int groups=0;
        std::cout<<(entry ? "entry" : "column")<<", "<<pairs.size()<<" pairs\n";
        for (int start=0; start<int(order.size()); ) {
            int i=order[start], end=start+1;
            while (end<int(order.size()) && cmp(i,order[end])==0) ++end;
            if (end<int(order.size())) require(cmp(i,order[end])>0);
            require(end-start<int(sizes.size()));
            ++sizes[end-start];
            for (int j=start; j<end; ++j) {
                auto [p,q]=pairs[order[j]];
                for (int k=start; k<j; ++k) {
                    auto [r,s]=pairs[order[k]];
                    bool plus=(p*s-q*r)%65536==0;
                    bool minus=(p*s+q*r)%65536==0;
                    require(plus!=minus);
                    same+=plus;
                    opposite+=minus;
                }
            }
            auto [p0,q0]=pairs[i];
            int residue=p0*inverse[q0]%65536;
            residue=std::min(residue,65536-residue);
            if (larger && residue==85) require(groups==(entry ? 20 : 25) && end-start==50);
            if (extended) {
                auto check=[&](int target,int rank1,int rank2,int size) {
                    if (residue==target)
                        require(groups+1==(entry ? rank1 : rank2) && end-start==size);
                };
                check(31,37,41,133);
                check(33,42,47,249);
                check(85,27,35,218);
                check(127,49,64,195);
                check(129,48,65,227);
            }
            if (groups<int(expected.size()) || ((larger || extended) && residue==85)) {
                int a=classes[i];
                long double ratio=static_cast<long double>(hi.values[a])/lo.values[a]
                                 *lo.denominator/hi.denominator;
                if (groups<int(expected.size())) require(residue==expected[groups]);
                std::cout<<"distinct "<<groups+1<<", positions "<<start+1<<"-"<<end
                         <<", residue "<<residue<<", "
                         <<std::fixed<<std::setprecision(10)<<-std::log2(ratio)/4;
                for (int j=start; j<end; ++j) {
                    auto [r,s]=pairs[order[j]];
                    std::cout<<"  "<<r<<'/'<<s;
                }
                std::cout<<'\n';
            }
            ++groups;
            start=end;
        }
        require(groups==int(representatives.size()));
        if (extended) {
            require(same==176301092 && opposite==176501314 && sizes[455]==2);
        } else if (larger) {
            require(same==10985044 && opposite==11087846 && sizes[120]==2);
        } else {
            require(same==662274 && opposite==704826);
            require(sizes==std::vector<int>{
                0,435,14,20,28,40,48,66,110,262,360,746,1912,4244,4288,2040,
                726,288,134,94,70,56,40,26,22,18,16,8,10,6,6,2});
        }
        std::cout<<groups<<" distinct scores, tied pairs "<<same<<" same sign, "
                 <<opposite<<" opposite signs\n";
        for (int i=1; i<int(sizes.size()); ++i) if (sizes[i])
            std::cout<<i<<":"<<sizes[i]<<" ";
        std::cout<<'\n';
    }
}

// For each possible rank-22 key, compare its saturated rank with
// its rank at the first height where the given center occurs.
void projection22() {
    constexpr int modulus=65536;
    std::vector<Pair> representatives;
    for (int r=1;r<modulus/2;r+=2) representatives.emplace_back(r,1);
    std::vector<int> first(modulus/2,modulus);
    for(int q=1;q<=4097;q+=2) {
        int inverse=1;
        for(int b=2;b<modulus;b*=2) if ((inverse*q)&b) inverse+=b;
        require(inverse*q%modulus==1);
        for(int p=1;p<=4097;p+=2) {
            if (std::gcd(p,q)!=1) continue;
            int r=p*inverse%modulus;
            r=std::min(r,modulus-r);
            first[r]=std::min(first[r],std::max(p,q));
        }
    }
    for (bool entry:{true,false}) {
        auto lo=compute(12,entry,representatives);
        auto hi=compute(16,entry,representatives);
        std::vector<int> order(representatives.size());
        std::iota(order.begin(),order.end(),0);
        auto cmp=[&](int a,int b) {
            return compare(hi.values[a],lo.values[a],hi.values[b],lo.values[b]);
        };
        std::sort(order.begin(),order.end(),[&](int i,int j){ return cmp(i,j)>0; });
        std::vector<int> rank(modulus/2);
        for(size_t j=0;j<order.size();++j) {
            if (j) require(cmp(order[j-1],order[j])>0);
            rank[2*order[j]+1]=int(j)+1;
        }
        auto check=[&](int r,int a,int b,int low=0) {
            require(rank[r]==(entry?a:b));
            if(low) {
                int place=1;
                for(int i:order) {
                    int t=2*i+1;
                    if(rank[t]<rank[r] && first[t]<=r) ++place;
                }
                require(first[r]<=r && place==low);
            }
        };
        check(511,159,371,entry?80:221);
        check(4095,101,70,entry?88:57);
        check(4097,103,69,entry?94:60);
        check(8191,8,8);
        check(8193,7,10);
        check(16383,5,6);
        check(16385,6,5);
        check(32767,2,2);
        check(1,1,1);
        std::cout<<(entry?"entry":"column")<<" ranks checked on all 16384 keys\n";
    }
}
}

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--projection22") {
        projection22();
        return 0;
    }
    bool eleventh=argc==2 && std::string(argv[1])=="--eleventh";
    bool run12=argc==2 && std::string(argv[1])=="--twelfth";
    bool run13=argc==2 && std::string(argv[1])=="--thirteenth";
    bool run14=argc==2 && std::string(argv[1])=="--fourteenth";
    bool run16=argc==2 && std::string(argv[1])=="--sixteenth";
    bool run19=argc==2 && std::string(argv[1])=="--nineteenth";
    bool all=argc==2 && std::string(argv[1])=="--saturated";
    require(argc==1 || all || run19 || eleventh || run12 || run13 || run14 || run16);
    int limit=all ? 16385 : run19 ? 16383 : run16 ? 8191 :
              run14 ? 4095 : run13 ? 2047 : run12 ? 1023 : eleventh ? 511 : 255;
    std::vector<Pair> pairs;
    if (limit>8191) pairs.reserve(54409185);
    for (int p=1; p<=limit; p+=2)
        for (int q=1; q<=limit; q+=2)
            if (std::gcd(p,q)==1) pairs.emplace_back(p,q);
    if (all || run19 || run12 || run13 || run14 || run16) {
        cached_ranks(pairs,limit);
        return 0;
    }
    require(pairs.size()==(eleventh ? 53187U : 13231U));
    for (bool entry:{true,false}) rank(entry,pairs,eleventh);
}
