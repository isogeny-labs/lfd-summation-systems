// g++ -O3 -std=c++17 check_minimizer.cpp -o /tmp/check_minimizer
// /tmp/check_minimizer
//
// Homogeneous interpolation on the first two projective row variables.
// The third variable is an exact symmetric quadratic. An integer iteration
// constructs a candidate; only the final, separate inequalities certify it.
#include <algorithm>
#include <array>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <stdexcept>
#include <string>
#include <vector>

using Int = std::int64_t;
using Wide = __int128; // GCC or Clang

struct Form {
    // a x^2 + 2 b x y + c y^2
    Int a, b, c;
    Form operator+(Form m) const { return {a+m.a, b+m.b, c+m.c}; }
    Form operator*(Int s) const { return {s*a, s*b, s*c}; }
    Form push(int bit) const {
        // (x,y) A_bit is (x+y,-2y) or (-2x,x+y).
        if (bit == 0) return {a, a-2*b, a-4*b+4*c};
        return {4*a-4*b+c, c-2*b, c};
    }
    bool positive() const { return a>0 && Wide(a)*c>Wide(b)*b; }
    Int size() const { return std::max({std::abs(a),std::abs(b),std::abs(c)}); }
};

struct Ray { int x,y; };
struct Weights { int i,j,u,v; };
struct Edge { int next,i,j,k; };
enum class Test { OneLower, ThreeLower, ThreeUpper, FiveBoth, FiveUpper, OtherUpper, ElevenBoth, FourthUpper, FifthUpper, SeventhUpper, EighthUpper, TenthUpper, EleventhUpper, ThirteenthUpper, FourteenthUpper, SixteenthUpper, Rank22Upper };
struct Mesh {
    Test test;
    int n, count, zero;
    Int scale;
    std::vector<std::array<Weights,3>> points;
    std::vector<std::vector<Edge>> edges;

    // Up to overall sign, (x,y) = (u*ray[i] + v*ray[j])/n.
    // Sign choices are harmless for functions even in each argument.
    Weights weights(int x, int y) const {
        if (x+y<0 || (x+y==0 && x<0)) { x=-x; y=-y; }
        // The oriented half square runs up its right edge then left on top.
        int r=std::max(x,y);
        if (r<=0 || r>6*n) throw std::logic_error("radius");
        int t=(x>y ? r+y : 3*r-x)*n;
        int i=t/r, v=t%r;
        if (i<0 || i>=count) throw std::logic_error("ray");
        return {i,(i+1)%count,r-v,v};
    }

    Mesh(int p, int q, int mesh, Test mode):test(mode),n(mesh),count(4*n),zero(q-1),
        scale(100000000),edges(p+2*q-1) {
        if (test==Test::TenthUpper || test==Test::EleventhUpper || test==Test::ThirteenthUpper || test==Test::FourteenthUpper || test==Test::SixteenthUpper || test==Test::Rank22Upper) {
            if(n!=12) throw std::logic_error("upper mesh must have radius 12");
            scale=60000000000LL;
        } else if (test==Test::EighthUpper) {
            if(n>48) throw std::logic_error("eighth upper mesh");
            scale=n<=8 ? 3000000000000LL : n<=24 ? 300000000000LL : 30000000000LL;
        } else if (test==Test::SeventhUpper) {
            if (n>48) throw std::logic_error("small-pair upper mesh");
            scale=n<=8 ? 100000000000 : n<=24 ? 10000000000 : 1000000000;
        } else if (test==Test::FifthUpper) {
            scale=n<=16 ? 100000000000 : n<=32 ? 10000000000 : 100000000;
        } else if (test==Test::FourthUpper) {
            if (n>48) throw std::logic_error("fourth upper mesh");
            scale=n<=16 ? 100000000000 : n<=32 ? 10000000000 : 1000000000;
        } else if (test==Test::ThreeUpper || test==Test::FiveUpper || test==Test::OtherUpper) {
            if (n>16) throw std::logic_error("upper mesh");
            scale=100000000000;
        }
        if (n<1 || n>160) throw std::logic_error("mesh range");
        std::vector<Ray> rays;
        for (int i=-n;i<n;++i) rays.push_back({n,i});
        for (int i=-n;i<n;++i) rays.push_back({-i,n});
        // Add all preimages under A0 and A1, clearing denominators by 2.
        for (int i=0;i<count;++i) {
            auto [x,y]=rays[i];
            rays.push_back({2*x+y,-y});
            rays.push_back({-x,2*y+x});
        }
        for (auto [x,y]:rays)
            points.push_back({weights(x+y,-2*y), weights(-2*x,x+y), weights(x,y)});
        for (int c=1-q;c<p+q;++c) {
            for (int t=0;t<8;++t) {
                int i=t>>2, j=(t>>1)&1, k=t&1;
                int d=2*c+q*(i-j)-p*k;
                if (-q<d && d<p+q) edges[c+q-1].push_back({d+q-1,i,j,k});
            }
        }
    }

    // Every returned form includes the common factor n^2.
    Form eval(const std::vector<Form>& f, int state, Weights x, Weights y) const {
        auto a=f.data()+state*count*count;
        return (a[x.i*count+y.i]*y.u + a[x.i*count+y.j]*y.v)*x.u
             + (a[x.j*count+y.i]*y.u + a[x.j*count+y.j]*y.v)*x.v;
    }
    Form transfer(const std::vector<Form>& f, int state, int i, int j) const {
        Form v{};
        for (auto e:edges[state])
            v=v+eval(f,e.next,points[i][e.i],points[j][e.j]).push(e.k);
        return v;
    }

    // Each interpolation costs a factor (6n)^2, each transfer at most 8*9 more.
    // Lower tests have entries bounded by (200*72+4983)*(6*160)^2*10^8 < 2^61.
    // Upper tests use at most (20*72+499)*(6*16)^2*10^11 < 2^61.
    // FifthUpper uses the same bound, reducing the scale at 24 and 96.
    // TenthUpper, EleventhUpper and ThirteenthUpper: (47*72+1167)*(6*12)^2*6*10^10 < 2^61.
    // Rank22Upper: (200*72+4963)*(6*12)^2*6*10^10 < 2^63.
    // SixteenthUpper: (125*72+3102)*(6*12)^2*6*10^10 < 2^62.
    // FourteenthUpper: (50*72+1241)*(6*12)^2*6*10^10 < 2^61.
    // EighthUpper: (6*72+149)*(6*8)^2*3*10^12 < 2^62.
    // SeventhUpper: (200*72+4969)*(6*8)^2*10^11 < 2^62,
    // with smaller scales at larger radii.
    // FourthUpper uses at most (50*72+1243)*(6*16)^2*10^11 < 2^62.
    // Its larger meshes have successively smaller scales. Determinants
    // and rescaling use Wide.
    std::vector<Form> candidate(int steps) const {
        std::vector<Form> f(edges.size()*count*count,Form{scale,0,scale}), g(f);
        for (int step=0;step<steps;++step) {
            Int top=0;
            for (int c=0;c<int(edges.size());++c)
                for (int i=0;i<count;++i) for (int j=0;j<count;++j) {
                    Form v=transfer(f,c,i,j);
                    g[(c*count+i)*count+j]=v;
                    top=std::max(top,v.size());
                }
            if (!top) throw std::logic_error("zero iterate");
            auto rescale=[this,top](Int v) {return Int(Wide(v)*scale/top);};
            for (auto& v:g) v={rescale(v.a),rescale(v.b),rescale(v.c)};
            f.swap(g);
        }
        return f;
    }

    bool verify(const std::vector<Form>& f) const {
        for (auto v:f) if (!v.positive() || v.size()>scale) return false;
        // Only paths ending at carry zero enter the exact congruence.
        // At that state det/trace > 2*scale / 65536 suffices.
        if (test==Test::ThreeUpper || test==Test::FiveUpper || test==Test::OtherUpper) {
            for (int j=zero*count*count;j<(zero+1)*count*count;++j) {
                auto [a,b,c]=f[j];
                if (65536*(Wide(a)*c-Wide(b)*b) <= Wide(2)*scale*(a+c))
                    return false;
            }
        }
        for (int c=0;c<int(edges.size());++c)
            for (int i=0;i<int(points.size());++i)
                for (int j=0;j<int(points.size());++j) {
                    Form lhs=transfer(f,c,i,j);
                    Form rhs=eval(f,c,points[i][2],points[j][2]);
                    Form diff{};
                    switch (test) {
                    case Test::OneLower:   diff=lhs*100 + rhs*(-2507); break;
                    case Test::ThreeLower: diff=lhs*25 + rhs*(-624); break;
                    case Test::ThreeUpper: diff=rhs*25 + lhs*(-1); break;
                    case Test::FiveBoth:
                        if (!(rhs*4983 + lhs*(-200)).positive()) return false;
                        diff=lhs*32 + rhs*(-797);
                        break;
                    case Test::FiveUpper:  diff=rhs*499 + lhs*(-20); break;
                    case Test::OtherUpper: diff=rhs*249 + lhs*(-10); break;
                    case Test::ElevenBoth:
                        if (!(rhs*4951 + lhs*(-199)).positive()) return false;
                        diff=lhs*23 + rhs*(-572);
                        break;
                    case Test::Rank22Upper: diff=rhs*4963 + lhs*(-200); break;
                    case Test::SixteenthUpper: diff=rhs*3102 + lhs*(-125); break;
                    case Test::FourteenthUpper: diff=rhs*1241 + lhs*(-50); break;
                    case Test::ThirteenthUpper: diff=rhs*695 + lhs*(-28); break;
                    case Test::EleventhUpper: diff=rhs*720 + lhs*(-29); break;
                    case Test::TenthUpper: diff=rhs*1167 + lhs*(-47); break;
                    case Test::EighthUpper: diff=rhs*149 + lhs*(-6); break;
                    case Test::SeventhUpper: diff=rhs*4969 + lhs*(-200); break;
                    case Test::FifthUpper: diff=rhs*497 + lhs*(-20); break;
                    case Test::FourthUpper: diff=rhs*1243 + lhs*(-50); break;
                    }
                    if (!diff.positive()) return false;
                }
        return true;
    }
};

int fourth() {
    Mesh center(11,1,160,Test::ElevenBoth);
    if (!center.verify(center.candidate(48))) return 1;
    int checked=0;
#ifdef _OPENMP
    #pragma omp parallel for reduction(+:checked) schedule(dynamic)
#endif
    for (int p=1;p<=31;p+=2) for (int q=1;q<=31;q+=2) {
        if (std::gcd(p,q)!=1 || (q==1 && (p==1 || p==3 || p==5 || p==11))) continue;
        int n=8;
        if (q==1) {
            if (p==7 || p==9 || p==17 || p==31) n=12;
            if (p==15) n=24;
            if (p==21) n=48;
        }
        Mesh mesh(p,q,n,Test::FourthUpper);
        if (mesh.verify(mesh.candidate(48))) ++checked;
    }
    if (checked!=209) return 1;
    std::cout<<"572/23 < R(11) < 4951/199, 209 other odd pairs below 24.86\n";
    return 0;
}

int small_pairs(bool seventh) {
    int checked=0;
#ifdef _OPENMP
    #pragma omp parallel for reduction(+:checked) schedule(dynamic)
#endif
    for (int p=1;p<=31;p+=2) for (int q=1;q<=31;q+=2) {
        // The seventh comparison handles 17 separately on columns.
        if (std::gcd(p,q)!=1) continue;
        if (q==1 && (p==1 || p==3 || p==5 || p==11 || p==15 || p==21 || (seventh && p==17))) continue;
        int n=8;
        if (q==1) {
            if (p==9 || p==13 || p==31) n=12;
            if (p==7) n=24;
            if (p==17) n=96;
        }
        Mesh mesh(p,q,n,seventh ? Test::SeventhUpper : Test::FifthUpper);
        if (mesh.verify(mesh.candidate(48))) ++checked;
        else std::cerr<<"failed "<<p<<"/"<<q<<" at mesh "<<n<<"\n";
    }
    if (checked!=(seventh ? 206 : 207)) return 1;
    std::cout<<checked<<" other odd pairs below "<<(seventh ? "24.845" : "24.85")<<"\n";
    return 0;
}

int eighth_pairs() {
    int checked=0;
#ifdef _OPENMP
    #pragma omp parallel for reduction(+:checked) schedule(dynamic)
#endif
    for (int p=1;p<=63;p+=2) for (int q=1;q<=63;q+=2) {
        if (std::gcd(p,q)!=1) continue;
        // Seven previous centers and the two column comparisons.
        if (q==1 && (p==1 || p==3 || p==5 || p==7 || p==11 ||
                     p==15 || p==17 || p==21 || p==43)) continue;
        for (int n:{8,12,24,48}) {
            Mesh mesh(p,q,n,Test::EighthUpper);
            if (mesh.verify(mesh.candidate(48))) {
                ++checked;
                break;
            }
            if (n==48) std::cerr<<"failed "<<p<<"/"<<q<<" at mesh "<<n<<"\n";
        }
    }
    if (checked!=816) return 1;
    std::cout<<checked<<" other odd pairs below 149/6\n";
    return 0;
}

int main(int argc,char** argv) {
    if (argc==2 && std::string(argv[1])=="--rank22") {
        Mesh mesh(1,3,12,Test::Rank22Upper);
        if(!mesh.verify(mesh.candidate(48))) return 1;
        std::cout<<"R(1/3) < 4963/200\n";
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--sixteenth") {
        Mesh mesh(1,3,12,Test::SixteenthUpper);
        if(!mesh.verify(mesh.candidate(48))) return 1;
        std::cout<<"R(1/3) < 3102/125\n";
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--fourteenth") {
        Mesh mesh(1,3,12,Test::FourteenthUpper);
        if(!mesh.verify(mesh.candidate(48))) return 1;
        std::cout<<"R(1/3) < 1241/50\n";
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--thirteenth") {
        Mesh mesh(1,3,12,Test::ThirteenthUpper);
        if(!mesh.verify(mesh.candidate(48))) return 1;
        std::cout<<"R(1/3) < 695/28\n";
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--eleventh") {
        Mesh mesh(1,3,12,Test::EleventhUpper);
        if(!mesh.verify(mesh.candidate(48))) return 1;
        std::cout<<"R(1/3) < 720/29\n";
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--tenth") {
        for(auto [p,q]:std::array<std::array<int,2>,3>{{{1,3},{127,1},{255,1}}}) {
            Mesh mesh(p,q,12,Test::TenthUpper);
            if(!mesh.verify(mesh.candidate(48))) return 1;
            std::cout<<"R("<<p<<"/"<<q<<") < 1167/47\n";
        }
        return 0;
    }
    if (argc==2 && std::string(argv[1])=="--eighth") return eighth_pairs();
    if (argc==2 && std::string(argv[1])=="--seventh") return small_pairs(true);
    if (argc==2 && std::string(argv[1])=="--fifth") return small_pairs(false);
    if (argc==2 && std::string(argv[1])=="--fourth") return fourth();
    if (argc!=1) throw std::logic_error("expected no arguments, --fourth, --fifth, --seventh, --eighth, --tenth, --eleventh, --thirteenth, --fourteenth or --sixteenth");
    Mesh lower(3,1,160,Test::ThreeLower);
    if (!lower.verify(lower.candidate(48))) {
        std::cerr<<"failed 3/1 lower bound\n";
        return 1;
    }
    Mesh five(5,1,160,Test::FiveBoth);
    if (!five.verify(five.candidate(48))) {
        std::cerr<<"failed 5/1 enclosure\n";
        return 1;
    }
    int checked=0;
    // Optional -fopenmp parallelizes independent slope checks.
#ifdef _OPENMP
    #pragma omp parallel for reduction(+:checked) schedule(dynamic)
#endif
    for (int p=1;p<=31;p+=2) for (int q=1;q<=31;q+=2) {
        if (std::gcd(p,q)!=1) continue;
        bool three=(p==3 && q==1);
        int n=(p==q ? 64 : three ? 16 : p==5 && q==1 ? 12 : 8);
        Test mode=p==q ? Test::OneLower : three ? Test::ThreeUpper :
                  p==5 && q==1 ? Test::FiveUpper : Test::OtherUpper;
        for (;;) {
            Mesh mesh(p,q,n,mode);
            if (mesh.verify(mesh.candidate(48))) { ++checked; break; }
            if (mode==Test::OtherUpper && n<16) { n+=4; continue; }
#ifdef _OPENMP
            #pragma omp critical
#endif
            std::cerr<<"failed "<<p<<"/"<<q<<" mesh "<<n<<"\n";
            break;
        }
    }
    if (checked!=213) return 1;
    std::cout<<"h=2: R(1) > 25.07, 25 > R(3) > 24.96, 24.90625 < R(5) < 24.915, 210 other odd pairs below 24.90\n";
}
