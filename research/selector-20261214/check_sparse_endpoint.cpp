// Sparse comparison on nested square meshes. See sparse_endpoint.md.
// Only the integer test in verify() is a proof. No rounding direction
// or convergence guarantee is required of the floating-point search.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <numeric>
#include <set>
#include <stdexcept>
#include <string>
#include "sparse_knots.hpp"

namespace {
using namespace std;
using Int=int64_t;
using Wide=__int128;
constexpr int m=aligned::radius;
constexpr double normalizer=24.81625;
constexpr Int denominator=10000000;
void require(bool ok){
    if(!ok)throw logic_error("sparse endpoint comparison");
}

template<class T> struct Form {
    T a,b,c;
    Form operator*(T t)const{return {a*t,b*t,c*t};}
    Form operator+(Form x)const{return {a+x.a,b+x.b,c+x.c};}
    Form operator-(Form x)const{return {a-x.a,b-x.b,c-x.c};}
    Form push(int k)const{
        return k?Form{4*a,-2*(a+b),a+2*b+c}:Form{a+2*b+c,-2*(b+c),4*c};
    }
    Form flip()const{return {c,b,a};}
};

template<class T> struct Edge {
    int i,j;
    T a,b;
    Edge flip(int n)const{return {(n-i)%n,(n-j)%n,a,b};}
};
template<class T> using Map=vector<array<Edge<T>,3>>;
using F=Form<double>;
using Z=Form<Int>;
using E=Edge<double>;

vector<int> reflect(vector<int> ticks){
    require(ticks.front()==0 && ticks.back()==2*m);
    require(find(ticks.begin(),ticks.end(),m)!=ticks.end());
    for(int i=int(ticks.size())-2;i>=0;--i)ticks.push_back(4*m-ticks[i]);
    for(int i=0;i+1<int(ticks.size());i++){
        int d=ticks[i+1]-ticks[i];
        require(d>0 && m%d==0 && ticks[i]%d==0);
    }
    return ticks;
}

// Positive homogeneous interpolation weights in units of 1/m.
// A sector ending at the antipode has right index zero.
Edge<Int> project(int x,int y,const vector<int>& ticks,int limit){
    if(x+y<0 || (x+y==0 && x<0)){x=-x;y=-y;}
    Int s=max(x,y),v=m*(x<y?3*s-x:s+y);
    require(s>=1 && s<=limit*m);
    int n=int(ticks.size())-1;
    int i=int(upper_bound(ticks.begin(),ticks.end(),v/s)-ticks.begin())-1;
    require(i>=0 && i<n);
    Int w=(v-s*ticks[i])/(ticks[i+1]-ticks[i]);
    require(w>=0 && w<s && v==(s-w)*ticks[i]+w*ticks[i+1]);
    return {i,(i+1)%n,s-w,w};
}

struct Sparse {
    const int p,h;
    const bool lower;
    vector<int> fineTicks=reflect(aligned::fine_half);
    vector<int> coarseTicks=reflect(aligned::coarse_half);
    const int n=int(fineTicks.size())-1,b=int(coarseTicks.size())-1;
    vector<int> embed;
    vector<pair<int,int>> points;
    Map<double> fine,coarse;
    vector<F> f,g,loss;

    Sparse(int odd,bool below):p(odd),h((p+1)/2),lower(below){
        require(1<=p && p<=1025 && p%2 && b==192 && n==1792);
        for(int t:coarseTicks){
            int i=int(lower_bound(fineTicks.begin(),fineTicks.end(),t)-fineTicks.begin());
            require(i<=n && fineTicks[i]==t);
            embed.push_back(i);
        }
        // Keep a single representative per unoriented ray. In the
        // lower test also include preimages under both linear maps.
        set<pair<int,int>> seen;
        auto add=[&](int x,int y){
            if(x+y<0 || (x+y==0 && x<0)){x=-x;y=-y;}
            int d=gcd(x,y);
            if(seen.emplace(x/d,y/d).second)points.emplace_back(x,y);
        };
        for(int pass=0;pass<=int(lower);pass++)for(int i=0;i<n;i++){
            int t=fineTicks[i],x=t<2*m?m:3*m-t,y=t<2*m?t-m:m;
            if(pass==0)add(x,y);
            else{add(2*x,x-y);add(y-x,2*y);}
        }
        require(points.size()==size_t(lower?4342:n));
        fine=approximate(stencils(fineTicks));
        coarse=approximate(stencils(coarseTicks));
    }

    Map<Int> stencils(const vector<int>& ticks)const{
        Map<Int> result;
        for(auto [x,y]:points){
            int limit=lower?4:3;
            result.push_back({project(x,x-2*y,ticks,limit),project(y-2*x,y,ticks,limit),
                              project(x,y,ticks,lower?2:1)});
        }
        return result;
    }

    static Map<double> approximate(const Map<Int>& input){
        Map<double> out(input.size());
        for(size_t i=0;i<input.size();i++)for(int j=0;j<3;j++){
            auto [x,y,u,v]=input[i][j];
            out[i][j]={x,y,double(u)/m,double(v)/m};
        }
        return out;
    }

    // The stored first coordinate is fine and the second is coarse.
    // The coarse-coarse overlap is symmetric. In integer mode all
    // three terms below have a common factor m^2.
    template<class T>
    Form<T> eval(const vector<Form<T>>& data,const Map<T>& fi,const Map<T>& co,
                 int c,int i,int j,int u,int v)const{
        bool flip=c>=h;
        auto x=fi[i][u],y=fi[j][v],X=co[i][u],Y=co[j][v];
        if(flip){
            c=p-c;
            x=x.flip(n);y=y.flip(n);X=X.flip(b);Y=Y.flip(b);
        }
        auto q=data.data()+c*b*n;
        auto get=[&](Edge<T> a,Edge<T> d){
            auto left=q+a.i*b,right=q+a.j*b;
            return (left[d.i]*d.a+left[d.j]*d.b)*a.a+
                   (right[d.i]*d.a+right[d.j]*d.b)*a.b;
        };
        auto overlap=X;
        overlap.i=embed[X.i];
        overlap.j=embed[X.j];
        Form<T> z=get(x,Y)+get(y,X)-get(overlap,Y);
        return flip?z.flip():z;
    }

    template<class T>
    Form<T> step(const vector<Form<T>>& data,const Map<T>& fi,const Map<T>& co,
                 int c,int x,int y)const{
        Form<T> sum{};
        for(int k:{0,1}){
            int j=(c+k)%2;
            Form<T> q=eval(data,fi,co,(c+j+p*k)/2,x,y,0,1-j)
                     +eval(data,fi,co,(c-j+p*k)/2,x,y,1,j);
            sum=sum+q.push(k);
        }
        return sum;
    }

    // Search only. Precompute the correction for the coordinate
    // sampled on the coarse mesh at this target and branch.
    void update(int c){
        struct Branch{
            const F* row;
            int digit;
            bool flip;
            vector<E> image;
            vector<F> correction;
        } branches[4];
        for(int k:{0,1})for(int u:{0,1}){
            int j=(c+k)%2,v=u?j:1-j;
            int child=(c+(u?-j:j)+p*k)/2;
            auto& a=branches[2*k+u];
            a.digit=u;
            a.flip=child>=h;
            if(a.flip)child=p-child;
            auto q=a.row=f.data()+child*b*n;
            a.image.resize(b);
            a.correction.resize(b*b);
            for(int t=0;t<b;t++){
                E y=fine[embed[t]][v],Y=coarse[embed[t]][v];
                if(a.flip){y=y.flip(n);Y=Y.flip(b);}
                a.image[t]=Y;
                for(int l=0;l<b;l++){
                    a.correction[l*b+t]=(q[y.i*b+l]*y.a+q[y.j*b+l]*y.b)
                        -(q[embed[Y.i]*b+l]*Y.a+q[embed[Y.j]*b+l]*Y.b);
                }
            }
        }
        vector<F> tmp(4*b);
        for(int i=0;i<n;i++){
            for(int z=0;z<4;z++){
                auto& a=branches[z];
                E x=fine[i][a.digit],X=coarse[i][a.digit];
                if(a.flip){x=x.flip(n);X=X.flip(b);}
                auto qi=a.row+x.i*b,qj=a.row+x.j*b;
                auto ci=a.correction.data()+X.i*b,cj=a.correction.data()+X.j*b;
                for(int l=0;l<b;l++){
                    E Y=a.image[l];
                    F t=(qi[Y.i]*Y.a+qi[Y.j]*Y.b)*x.a+
                        (qj[Y.i]*Y.a+qj[Y.j]*Y.b)*x.b+ci[l]*X.a+cj[l]*X.b;
                    tmp[z*b+l]=a.flip?t.flip():t;
                }
            }
            for(int l=0;l<b;l++){
                g[(c*n+i)*b+l]=((tmp[l]+tmp[b+l]).push(0)+
                                 (tmp[2*b+l]+tmp[3*b+l]).push(1))*(1./normalizer);
            }
        }
    }

    // Estimate the loss from interpolating the child sum along one
    // coordinate. Charge both incident vertices for its positive part.
    void adjust(int c){
        vector<F> local(n*b);
        for(int j=n;j<int(fine.size());j++){
            E x=fine[j][2];
            for(int t=0;t<b;t++){
                F e=g[(c*n+x.i)*b+t]*x.a+g[(c*n+x.j)*b+t]*x.b
                    -step(f,fine,coarse,c,j,embed[t])*(1./normalizer);
                e=e*(1./(x.a+x.b));
                auto mark=[&](F& v){
                    F a=e-v;
                    double mid=.5*(a.a+a.c),s=.5*(a.a-a.c),r=sqrt(s*s+a.b*a.b);
                    if(mid+r<=0)return;
                    if(mid>=r){v=e;return;}
                    v=v+F{r+s,a.b,r-s}*((mid+r)/(2*r));
                };
                if(x.a)mark(local[x.i*b+t]);
                if(x.b)mark(local[x.j*b+t]);
            }
        }
        for(int i=0;i<n;i++)for(int t=0;t<b;t++){
            E x=coarse[i][2];
            loss[(c*n+i)*b+t]=local[i*b+t]+local[embed[t]*b+x.i]*x.a+
                              local[embed[t]*b+x.j]*x.b;
        }
    }

    void search(int steps){
        f.assign(h*n*b,F{1,0,1});
        g=f;
        if(lower)loss.resize(f.size());
        int total=steps+(lower?30:0);
        for(int j=0;j<total;j++){
            #pragma omp parallel for
            for(int c=0;c<h;c++){
                update(c);
                if(lower && (j==steps || j>=total-6))adjust(c);
            }
            if(j>=steps){
                #pragma omp parallel for
                for(size_t i=0;i<g.size();i++)g[i]=g[i]-loss[i];
            }
            f.swap(g);
            if((j+1)%8==0)cout<<p<<" sweep "<<j+1<<endl;
        }
        vector<F>().swap(g);
        vector<F>().swap(loss);
        for(int c=0;c<h;c++)for(int i=0;i<b;i++)for(int j=0;j<i;j++)
            f[(c*n+embed[i])*b+j]=f[(c*n+embed[j])*b+i];
    }

    static bool positive(Z z){
        return z.a>0 && z.c>0 && Wide(z.a)*z.c>Wide(z.b)*z.b;
    }

    bool accepts(Z P,Z Q,Int cap)const{
        // Truncate toward zero. Subtract two on each diagonal to
        // dominate the symmetric error by its maximum row sum.
        auto sub=[&](Int x,Int y){
            Wide z=Wide(x)*cap-Wide(y)*denominator;
            Wide v=(lower?-z:z)/(Wide(1)<<24);
            require(v>-(Wide(1)<<62) && v<(Wide(1)<<62));
            return Int(v);
        };
        return positive({sub(P.a,Q.a)-2,sub(P.b,Q.b),sub(P.c,Q.c)-2});
    }

    Int verify(){
        auto fi=stencils(fineTicks),co=stencils(coarseTicks);
        double mx=0;
        for(F v:f)mx=max({mx,abs(v.a),abs(v.b),abs(v.c)});
        const Int scale=lower?1000000000LL:4000000000LL;
        auto rounded=[&](double x){
            require(isfinite(x) && mx>0);
            Int a=llround(x/mx*scale);
            require(a>=-scale && a<=scale);
            return a;
        };
        vector<Z> z(f.size());
        for(size_t i=0;i<f.size();i++){
            auto a=f[i];
            z[i]={rounded(a.a),rounded(a.b),rounded(a.c)};
        }
        vector<F>().swap(f);
        for(int c=0;c<h;c++)for(int i=0;i<b;i++)for(int j=0;j<i;j++){
            Z a=z[(c*n+embed[i])*b+j],q=z[(c*n+embed[j])*b+i];
            require(a.a==q.a && a.b==q.b && a.c==q.c);
        }
        const int r=int(points.size());
        Int count=0,top=lower?260000000:248000000;
        #pragma omp parallel reduction(+:count)
        {
            Int cap=lower?260000000:248000000;
            #pragma omp for
            for(int c=0;c<h;c++)for(int i=0;i<r;i++)for(int j=0;j<=i;j++){
                Z P=eval(z,fi,co,c,i,j,2,2),Q=step(z,fi,co,c,i,j);
                require(positive(P));
                if(!accepts(P,Q,cap)){
                    Int pass=lower?240000000:260000000;
                    require(accepts(P,Q,pass));
                    while(abs(pass-cap)>1){
                        Int mid=(cap+pass)/2;
                        if(accepts(P,Q,mid))pass=mid;
                        else cap=mid;
                    }
                    // Weakening a cap preserves previous exact comparisons
                    // since the parent is positive definite.
                    cap=pass;
                }
                ++count;
            }
            #pragma omp critical
            top=lower?min(top,cap):max(top,cap);
        }
        require(count==Int(h)*r*(r+1)/2);
        cout<<"R("<<p<<") "<<(lower?"> ":"< ")<<top<<"/"<<denominator
            <<" at "<<count<<" pairs"<<endl;
        return top;
    }
};
}

int main(int argc,char** argv){
    require(argc==2);
    string mode=argv[1];
    if(mode=="--upper511"){
        Sparse op(511,false);
        op.search(80);
        require(op.verify()<=248152434);
    }else if(mode=="--upper513"){
        Sparse op(513,false);
        op.search(80);
        require(op.verify()<=248149736);
    }else if(mode=="--lower511"){
        Sparse op(511,true);
        op.search(80);
        require(op.verify()>=248152219);
    }else if(mode=="--sample"){
        Sparse up(15,false),down(3,true);
        up.search(72);
        require(up.verify()<=248526614);
        down.search(64);
        require(down.verify()>=249729734);
    }else if(mode=="--upper129"){
        Sparse op(129,false);
        op.search(72);
        require(op.verify()<=248163001);
    }else if(mode=="--lower129"){
        Sparse op(129,true);
        op.search(72);
        require(op.verify()>=248162788);
    }else if(mode=="--lower1023"){
        Sparse op(1023,true);
        op.search(80);
        require(op.verify()>=248162440);
    }else if(mode=="--upper1025"){
        Sparse op(1025,false);
        op.search(80);
        require(op.verify()<=248163721);
    }else if(mode=="--upper1023"){
        Sparse op(1023,false);
        op.search(80);
        require(op.verify()<=248162656);
    }else if(mode=="--lower1025"){
        Sparse op(1025,true);
        op.search(72);
        require(op.verify()>=248163505);
    }else throw logic_error("unknown comparison");
}
