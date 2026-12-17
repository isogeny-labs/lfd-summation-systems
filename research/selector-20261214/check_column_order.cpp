// g++ -std=c++17 -O3 check_column_order.cpp -o /tmp/check_column_order
// /tmp/check_column_order
// Exact low-bit transfer on the targets 0,...,p. Each entry is a quadratic
// in the last column; the first two columns use homogeneous interpolation.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <string>
#include <stdexcept>
#include <utility>
#include <vector>

using Int=std::int64_t;
constexpr Int scale=100000000;

struct Form {
    Int a,b,c; // a x^2 + 2 b x y + c y^2
    Form operator+(Form z) const {return {a+z.a,b+z.b,c+z.c};}
    Form operator-(Form z) const {return {a-z.a,b-z.b,c-z.c};}
    Form operator*(Int k) const {return {a*k,b*k,c*k};}
    Form push(int k) const {
        return k ? Form{4*a,-2*(a+b),a+2*b+c} : Form{a+2*b+c,-2*(b+c),4*c};
    }
    bool positive() const {return a>0 && __int128(a)*c>__int128(b)*b;}
};

struct Edge {int l,r; Int u,v;};

void verify(int p,int m,int num,int den,bool lower) {
    if ((p!=7 && p!=43 && p!=15 && p!=17 && p!=21) || m<1 || m>240 || num<1 || num>6400 || den<1 || den>260)
        throw std::logic_error("parameters");
    int n=4*m, size=n*n;
    auto edge=[=](int x,int y) {
        if (x+y<0 || (x+y==0 && x<0)) {x=-x; y=-y;}
        int r=std::max(x,y);
        if (r<=0 || r>6*m) throw std::logic_error("radius");
        int h=(x<y ? 3*r-x : r+y)*m, i=h/r, v=h%r;
        if (i<0 || i>=n) throw std::logic_error("sector");
        return Edge{i,(i+1)%n,r-v,v};
    };
    std::vector<std::array<Edge,3>> rows;
    std::set<std::pair<int,int>> seen;
    auto append=[&](int x,int y) {
        if (x+y<0 || (x+y==0 && x<0)) {x=-x; y=-y;}
        int g=std::gcd(x,y);
        if (seen.emplace(x/g,y/g).second)
            rows.push_back({edge(x,x-2*y),edge(y-2*x,y),edge(x,y)});
    };
    for (int i=0;i<n;++i) append(i<2*m ? m : 3*m-i,i<2*m ? i-m : m);
    if (int(rows.size())!=n) throw std::logic_error("mesh");
    for (int i=0;i<n;++i) {
        int x=i<2*m ? m : 3*m-i, y=i<2*m ? i-m : m;
        append(2*x,x-y);
        append(y-x,2*y);
    }
    std::vector<Form> f((p+1)*size,Form{scale,0,scale}), g(f);
    auto eval=[&](int c,Edge x,Edge y) {
        const Form *a=f.data()+c*size+x.l*n, *b=f.data()+c*size+x.r*n;
        return (a[y.l]*y.u+a[y.r]*y.v)*x.u + (b[y.l]*y.u+b[y.r]*y.v)*x.v;
    };
    auto step=[&](int t,int x,int y) {
        Form sum{};
        for (int k:{0,1}) {
            Form q{};
            for (int i:{0,1}) {
                int j=(t+i+k)%2, c=(t-i+j+p*k)/2;
                q=q+eval(c,rows[x][i],rows[y][j]);
            }
            sum=sum+q.push(k);
        }
        return sum;
    };

    // Bound before the comparison: four triples, factor at most four
    // in push, interpolation weights summing to at most (6m)^2.
    // (260*16+6400)*(6*240)^2*scale < 2^61.
    for (int it=0;it<48;++it) {
        Int top=0;
        for (int t=0;t<=p/2;++t) for (int x=0;x<n;++x) for (int y=0;y<n;++y) {
            Form z=step(t,x,y);
            g[t*size+x*n+y]=z;
            top=std::max({top,z.a,z.b,-z.b,z.c,-z.a,-z.c});
        }
        if (top<=0) throw std::logic_error("zero iterate");
        auto rescale=[=](Int v){return Int(__int128(v)*scale/top);};
        for (int t=0;t<=p/2;++t) for (int x=0;x<n;++x) for (int y=0;y<n;++y) {
            auto& z=g[t*size+x*n+y];
            z={rescale(z.a),rescale(z.b),rescale(z.c)};
            // Complementing digits supplies the other half of this guess.
            g[(p-t)*size+(n-x)%n*n+(n-y)%n]={z.c,z.b,z.a};
        }
        f.swap(g);
    }
    for (auto z:f) if (!z.positive()) throw std::logic_error("candidate");
    int count=int(rows.size());
    // For the corrected lower tests, reduce the vertex forms near each failed lower
    // comparison. The final independent test below checks every cone.
    if (lower && (p==7 || p==43 || p==15 || p==17)) {
        constexpr Int unit=10000000;
        for (int sweep=0;sweep<52;++sweep) {
            std::vector<Int> cuts(f.size());
            bool done=true;
            for (int t=0;t<=p;++t) for (int x=0;x<count;++x) for (int y=0;y<count;++y) {
                auto X=rows[x][2], Y=rows[y][2];
                Form base=eval(t,X,Y)*num, diff=step(t,x,y)*den-base;
                if (diff.positive()) continue;
                done=false;
                auto shrink=[](Int v,Int a){return Int(__int128(v)*a/unit);};
                auto passes=[&](Int a) {
                    Form gain{shrink(base.a,a),shrink(base.b,a),shrink(base.c,a)};
                    return (diff+gain).positive();
                };
                Int lo=0,hi=unit/2;
                while (hi-lo>1) {
                    Int mid=(lo+hi)/2;
                    if (passes(mid)) hi=mid;
                    else lo=mid;
                }
                auto mark=[&](int i,int j,Int weight) {
                    auto& cut=cuts[t*size+i*n+j];
                    if (weight) cut=std::max(cut,hi+2);
                };
                mark(X.l,Y.l,X.u*Y.u);
                mark(X.l,Y.r,X.u*Y.v);
                mark(X.r,Y.l,X.v*Y.u);
                mark(X.r,Y.r,X.v*Y.v);
            }
            if (done) break;
            for (size_t i=0;i<f.size();++i) if (cuts[i]) {
                Form z=f[i]*(unit-cuts[i]);
                f[i]={z.a/unit,z.b/unit,z.c/unit};
            }
        }
    }
    for (auto z:f) if (!z.positive()) throw std::logic_error("corrected candidate");
    for (int t=0;t<=p;++t) for (int x=0;x<count;++x) for (int y=0;y<count;++y) {
        Form child=step(t,x,y), parent=eval(t,rows[x][2],rows[y][2]);
        Form lhs=child*den, rhs=parent*num;
        if (p==21 && !(parent*2635-child*106).positive())
            throw std::logic_error("upper comparison at 21");
        if (!(lower ? lhs-rhs : rhs-lhs).positive())
            throw std::logic_error("comparison");
    }
    std::cout<<"R("<<p<<") "<<(lower ? "> " : "< ")<<num<<"/"<<den
             <<(p==21 ? " and < 2635/106" : "")<<", "<<count<<" refined rays, "<<(p+1)*count*count<<" checks\n";
}

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--eighth") {
        verify(7,216,6383,257,false);
        verify(7,96,4967,200,true);
        verify(43,96,2285,92,false);
        verify(43,96,4967,200,true);
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--seventh") {
        verify(17,96,1963,79,false);
        verify(17,144,2112,85,true);
        return 0;
    }
    if (argc>2 || (argc==2 && std::string(argv[1])!="--sixth"))
        throw std::logic_error("expected no arguments, --sixth, --seventh or --eighth");
    verify(15,72,4921,198,false);
    if (argc==2) {
        verify(15,156,2187,88,true);
        return 0;
    }
    verify(21,240,3281,132,true);
}
