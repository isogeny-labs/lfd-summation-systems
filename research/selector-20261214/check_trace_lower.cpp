// Candidate construction and exact tensor lower comparison for the second trace.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <vector>
using namespace std;
// In the tensor order 00,01,10,11 the rows of Q are
// (a,b,b,c), (b,d,c,e), (b,c,d,e), (c,e,e,f).
using Int=int64_t;
using Wide=__int128;
constexpr Int scale=10000000000LL;

template<class T> struct Q {
    T a,b,c,d,e,f;
    Q flip() const {return {f,e,c,d,b,a};}
    Q operator+(Q y)const{return {a+y.a,b+y.b,c+y.c,d+y.d,e+y.e,f+y.f};}
    Q operator-(Q y)const{return {a-y.a,b-y.b,c-y.c,d-y.d,e-y.e,f-y.f};}
    Q operator*(T k)const{return {a*k,b*k,c*k,d*k,e*k,f*k};}
    // Pull back by A0 tensor A0. Use flip/zero/flip for both bits one.
    Q zero() const {
        T u=a+2*b+d,v=b+2*c+e,w=d+2*e+f;
        return {u+2*v+w,-2*(v+w),4*(c+2*e+f),4*w,-8*(e+f),16*f};
    }
    // Sum the pullbacks by A0 tensor A1 and A1 tensor A0.
    Q mixed() const {
        T u=a+2*b+d,v=b+2*c+e,w=d+2*e+f;
        return {8*u,-2*(u+v)-8*(b+d),8*(b+d+c+e),u+2*v+w+16*d,-2*(v+w)-8*(d+e),8*w};
    }
    // Separate the alternating line, then use leading principal minors.
    bool positive() const {
        if(a<=0 || d<=c) return false;
        T g=d+c;
        return a*g>2*b*b && (a*g-2*b*b)*f+4*b*c*e>g*c*c+2*a*e*e;
    }
};
using Mat=Q<double>;
using Raw=Q<Int>;
struct Edge { int l,r,u,v; };
struct Mesh {
    int m,n,half,size,states;
    vector<int> weights;
    vector<array<Edge,3>> rays;
    vector<Mat> f;
    Mesh(int radius,vector<int> w):m(radius),n(4*m),half(n*(n+1)/2),size(w.size()),states(4*size),weights(w) {
        if(m!=144 || weights!=vector<int>{85,96,90,94}) throw logic_error("mesh");
        set<pair<int,int>> seen;
        auto add=[&](int x,int y){
            if(x+y<0 || (x+y==0 && x<0)) {x=-x;y=-y;}
            int g=gcd(x,y);
            if(seen.emplace(x/g,y/g).second)
                rays.push_back({edge(x,x-2*y,4),edge(y-2*x,y,4),edge(x,y,2)});
        };
        for(int j=0;j<2;++j) for(int i=0;i<n;++i) {
            int x=i<2*m?m:3*m-i, y=i<2*m?i-m:m;
            if(j) {add(2*x,x-y);add(y-x,2*y);}
            else add(x,y);
        }
        f.assign(static_cast<size_t>(half)*states,Mat{1,0,0,1,0,1});
    }
    Edge edge(int x,int y,int bound) const {
        if(x+y<0 || (x+y==0 && x<0)){x=-x;y=-y;}
        int r=max(x,y);
        if(r<1 || r>bound*m) throw logic_error("edge");
        int t=(x>y?r+y:3*r-x)*m, i=t/r,v=t%r;
        if(i<0 || i>=n) throw logic_error("ray");
        return {i,(i+1)%n,r-v,v};
    }
    static int idx(int x,int y){if(x>y)swap(x,y);return y*(y+1)/2+x;}
    template<class T> Q<T> eval(const vector<Q<T>>& table,int s,Edge x,Edge y,bool flip=false)const{
        if(flip) {
            x.l=x.l?n-x.l:0; x.r=x.r?n-x.r:0;
            y.l=y.l?n-y.l:0; y.r=y.r?n-y.r:0;
        }
        auto p=table.data()+s*half;
        auto blend=[&](int i){return p[idx(i,y.l)]*y.u+p[idx(i,y.r)]*y.v;};
        Q<T> q=blend(x.l)*x.u+blend(x.r)*x.v;
        return flip?q.flip():q;
    }
    // Low state bits a,b are addition carries. The other two store changes.
    // d is the digit relative to the previous digit after folding.
    template<class T> Q<T> digit(const vector<Q<T>>& table,int s,int x,int y,int d)const{
        int a=s&1,b=(s>>1)&1,h=s>>2;
        int base=4*((2*h+d)%size);
        auto pair_sum=[&](int A){
            int j=b^d;
            int u=base+A+2*((b+j)/2^d);
            int v=base+A+2*((b+2-j)/2^d);
            return eval(table,u,rays[x][0],rays[y][j],d)
                  +eval(table,v,rays[x][1],rays[y][1-j],d);
        };
        if(a!=d) return pair_sum(a^d).mixed();
        return pair_sum(d).zero()+pair_sum(1-d).flip().zero().flip();
    }
    Mat step(int s,int x,int y)const{
        return (digit(f,s,x,y,0)+digit(f,s,x,y,1)*(weights[s>>2]*.01))*(1./(m*m));
    }
    // Floating point proposes a table only. Estimate the loss at each
    // inverse image and reduce all incident vertices in the next block.
    void trial(int iters,bool adjust){
        vector<Mat> g(f.size());
        vector<double> loss(f.size());
        int nr=int(rays.size());
        for(int it=0;it<iters;++it){
            double top=0;
            #pragma omp parallel for reduction(max:top)
            for(int z=0;z<states*n;++z){
                int s=z/n,y=z%n;
                for(int x=0;x<=y;++x){
                    int at=s*half+idx(x,y);
                    g[at]=step(s,x,y);
                }
            }
            if(it==0 && adjust){
                #pragma omp parallel for schedule(dynamic)
                for(int s=0;s<states;++s) for(int y=n;y<nr;++y)for(int x=0;x<=y;++x){
                    Edge X=rays[x][2],Y=rays[y][2];
                    Mat p=eval(g,s,X,Y)*(1./(m*m));
                    Mat diff=step(s,x,y)-p;
                    double lo=0,hi=.1;
                    if(diff.positive()) continue;
                    for(int j=0;j<24;++j) {
                        double r=(lo+hi)/2;
                        if((diff+p*r).positive()) hi=r;
                        else lo=r;
                    }
                    auto mark=[&](int i,int j){
                        double& l=loss[s*half+idx(i,j)];
                        l=max(l,hi);
                    };
                    mark(X.l,Y.l);
                    if(X.v) mark(X.r,Y.l);
                    if(Y.v) mark(X.l,Y.r);
                    if(X.v && Y.v) mark(X.r,Y.r);
                }
            }
            #pragma omp parallel for reduction(max:top)
            for(int i=0;i<int(g.size());++i){
                g[i]=g[i]*(1-loss[i]);
                top=max({top,g[i].a,g[i].d,g[i].f});
            }
            #pragma omp parallel for
            for(int i=0;i<int(g.size());++i) f[i]=g[i]*(1/top);
            if(top<=0 || !isfinite(top)) throw logic_error("iteration");
        }
    }
    void verify()const {
        using Big=Q<Wide>;
        auto lift=[](Raw z){return Big{z.a,z.b,z.c,z.d,z.e,z.f};};
        vector<Raw> table;
        auto convert=[](double x){
            if(!isfinite(x) || abs(x)>1) throw logic_error("scale");
            return llround(x*scale);
        };
        for(auto q:f) {
            Raw z{convert(q.a),convert(q.b),convert(q.c),convert(q.d),convert(q.e),convert(q.f)};
            if(!lift(z).positive()) throw logic_error("base tensor");
            table.push_back(z);
        }
        int nr=int(rays.size());
        if(nr!=1406 || table.size()!=2658816) throw logic_error("grid");
        Int good=0;
        #pragma omp parallel for reduction(+:good) schedule(dynamic)
        for(int row=0;row<states*nr;++row) {
            int s=row/nr,y=row%nr;
            for(int x=0;x<=y;++x) {
                auto p=lift(eval(table,s,rays[x][2],rays[y][2]));
                auto c0=lift(digit(table,s,x,y,0)),c1=lift(digit(table,s,x,y,1));
                Big z=c0*100+c1*weights[s>>2]-p*12215;
                // Truncating each entry costs less than four in row sum.
                constexpr Wide den=Wide(1)<<27;
                Big test{z.a/den-4,z.b/den,z.c/den,z.d/den-4,z.e/den,z.f/den-4};
                if(test.positive())++good;
            }
        }
        cout<<table.size()<<" base tensors, "<<nr<<" refined rays, "<<good<<" checks passed"<<endl;
        if(good!=Int(states)*nr*(nr+1)/2) throw logic_error("comparison");
    }
};

int main(){
    Mesh op(144,{85,96,90,94});
    op.trial(60,false);
    op.trial(30,true);
    op.verify();
}
