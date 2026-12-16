// Expand a deterministic eight-ray sample in the original columns.
#include <atomic>
#include <random>
#define SELECTOR_MATRIX_TEST
#include "check_linked_quadratic.cpp"

namespace {
using Z=__int128_t;
constexpr int M=8;
vector<Entry> full;
array<Edge,M> edges[2];
array<int,M*(M+1)/2> rayX,rayY;
vector<I> weights;
bool ninth;
atomic<int> checks{0},passes{0};

void require(bool ok) {
    if(!ok) throw logic_error("expanded matrix comparison");
}

// Reconstruct the image from the two claimed endpoints. Work on the
// unreduced signed square, so the seam needs its own endpoint.
void check_grid(vector<int> ticks) {
    array<vector<Edge>,2> maps{build(ticks,0,false),build(ticks,1,false)};
    int m=int(maps[0].size());
    for(int i=m/2-1;i>=0;--i) ticks.push_back(1440-ticks[i]);
    vector<array<I,3>> rays;
    for(I t:ticks) {
        I x=min<I>(360,1080-t),y=min<I>(360,t-360);
        I d=10000*(x*x+y*y)-8769*x*y;
        I lo=0,hi=100000;
        while(hi-lo>1) {
            I mid=(hi+lo)/2;
            if(mid*mid<=d) lo=mid;
            else hi=mid;
        }
        require(lo>0 && lo*lo<=d && d<hi*hi);
        rays.push_back({x,y,lo});
    }
    for(int bit:{0,1}) for(int i=0;i<m;++i) {
        auto [l,r,u,v]=maps[bit].at(i);
        require(l>=0 && l<m && r==(l+1)%m && u+v<=3*Q);
        auto [x,y,n]=rays[i];
        auto [a,b,s]=rays[l];
        auto [c,d,t]=rays[l+1];
        I X=bit ? y-2*x : x,Y=bit ? y : x-2*y;
        I D=(a*d-b*c)*n,U=(X*d-Y*c)*s,V=(a*Y-b*X)*t;
        if(U<0) { U=-U; V=-V; }
        require(D>0 && U>0 && V>=0);
        auto upward=[&](Long k,I num) {
            Z excess=Z(k)*D-Z(Q)*num;
            require(excess>=0 && excess<D);
        };
        upward(u,U);
        upward(v,V);
        auto dual=maps[1-bit].at((m-i)%m);
        auto weight=[](Edge e,int k) {
            return k==e.l ? e.u : k==e.r ? e.v : Long(0);
        };
        for(int j=0;j<m;++j)
            require(weight(maps[bit][i],j)==weight(dual,(m-j)%m));
    }
    cout<<m<<" rays, "<<2*m<<" stencils checked"<<endl;
}

size_t id(int a,int u,int h,int e,int l,int x,int y) {
    return (((((a*18+u)*32+h)*2+e)*2+l)*M+x)*M+y;
}
int J(int x) { return (M-x)%M; }
void put(int a,int u,int h,int e,int l,int x,int y,Entry q) {
    auto& v=full.at(id(a,u,h,e,l,x,y));
    if(v.a) require(q.a==v.a && q.b==v.b && q.c==v.c);
    v=q;
}

array<I,3> project(const Entry* src,Edge x,Edge y) {
    array<I,3> v{};
    array<Z,3> err{};
    for(int d=0;d<3;++d) {
        auto get=[&](Entry a)->I {return d==0 ? a.a : d==1 ? a.b : a.c;};
        auto partial=[&](int r) {
            return I(y.u)*get(src[r*M+y.l])+I(y.v)*get(src[r*M+y.r]);
        };
        I q=Q,add=d==1 ? 0 : 2,L=partial(x.l),R=partial(x.r);
        v[d]=(I(x.u)*(L/q+add)+I(x.v)*(R/q+add))/q+add;
        err[d]=Z(v[d])*q*q-Z(x.u)*L-Z(x.v)*R;
        require(err[d]>-Z(9)*q*q && err[d]<Z(12)*q*q);
    }
    // The rounded matrix dominates the exact rational stencil.
    require(err[0]>0 && err[0]*err[2]>err[1]*err[1]);
    return v;
}

// Each tuple below is realized by an actual target with c=18, w=1.
// Bit 11 of t separates the two windows and may be left zero.
void compare(int a,int u,int h,int slot,int b,int z,int p,Wide lhs,Wide rhs,bool pass) {
    int x=rayX[p],y=rayY[p],e=slot/2,l=slot%2;
    int s=min(2,u),t=u-s+(a<<4)+(b<<10)+(l<<17),Y=e+2*z;
    int high=l;
    for(int j=0;j<5;++j) {
        high^=(h>>j)&1;
        t+=high<<(16-j);
    }
    auto label=[](int v,int j) {
        int w=0;
        for(int r=0;r<6;++r) w+=(((v>>(j-r))^(v>>(j-r-1)))&1)<<r;
        return w;
    };
    Entry v=full[id(a,u,h,e,l,x,y)];
    I den=weights[label(t,10)];
    // Equivalent to flooring 922493/922500 of the departing weight.
    if(ninth) den-=(7*den+922499)/922500;
    require(rhs.a==Z(2583)*v.a*den && rhs.b==Z(2583)*v.b*den && rhs.c==Z(2583)*v.c*den);

    array<Z,3> out{};
    for(int i:{0,1}) for(int j:{0,1}) for(int k:{0,1}) {
        if((s+t-i+j+k)%2) continue;
        int S=(s+t%2-i+j+k)/2,T=t/2+((Y+k)%2)*(1<<17),H=(Y+k)/2;
        int incoming=label(T,17);
        auto src=&full.at(id(T/16%64,S+T%16,incoming%32,H%2,T>>17,0,0));
        auto d=project(src,edges[i][x],edges[j][y]);
        // Substitute A_k applied to (1,0), (0,1) and (1,1).
        for(int r:{1,2,3}) {
            int X=r&1,B=r>>1;
            int X1=k ? B-2*X : X,Y1=k ? B : X-2*B;
            out[r-1]+=Z(weights[incoming])*(d[0]*X1*X1+2*d[1]*X1*Y1+d[2]*Y1*Y1);
        }
    }
    require(out[0]==lhs.a && out[1]==lhs.c && out[2]==Z(lhs.a)+2*lhs.b+lhs.c);
    Z d0=rhs.a-104*out[0],d2=rhs.c-104*out[1],d1=rhs.b-52*(out[2]-out[1]-out[0]);
    require(pass==(d0>0 && d2>0 && d0*d2>d1*d1));
    passes+=pass;
    ++checks;
}
}

int main(int argc,char** argv) {
    ninth=argc==2 && string(argv[1])=="--ninth";
    require(argc==1 || ninth);
    vector<int> ticks={0,138,360,540,720};
    check_grid(ticks);
    check_grid({0,180,288,360,432,480,540,617,720});
    check_grid(nodes(96,false)[0]);
    Transfer q(ticks,ninth);
    weights=q.w;
    for(int i:{0,1}) {
        auto map=build(ticks,i,false);
        copy(map.begin(),map.end(),edges[i].begin());
    }
    mt19937_64 rng(2097643);
    full.resize(size_t(64)*18*32*4*M*M);
    vector<Entry> f;
    for(int a=0;a<32;++a) for(int u=0;u<18;++u) for(int h=0;h<32;++h)
    for(int e:{0,1}) for(int l:{0,1}) {
        int p=0;
        for(int y=0;y<M;++y) for(int x=0;x<=y;++x,++p) {
            rayX[p]=x;
            rayY[p]=J(y);
            auto diag=[&]()->int32_t {return unit/2+1+rng()%(unit/2);};
            Entry v{diag(),int32_t(rng()%unit)-int32_t(unit/2),diag()};
            if((rng()&31)==0) v={unit,int32_t((rng()&1) ? unit-1 : 1-unit),unit};
            f.push_back(v);
            Entry t{v.c,v.b,v.a};
            put(a,u,h,e,l,x,J(y),v);
            put(a,u,h,e,l,y,J(x),v);
            put(63-a,17-u,h,e,1-l,J(x),y,t);
            put(63-a,17-u,h,e,1-l,J(y),x,t);
        }
    }
    for(auto v:full) require(v.a && v.c);
    require(f.size()==q.size());
    q.apply(f,nullptr);
    require(4*f.size()==size_t(checks) && passes>0 && passes<checks);
    cout<<checks<<" comparisons matched, "<<passes<<" positive and "
        <<checks-passes<<" failed the strict inequality"<<endl;
}
