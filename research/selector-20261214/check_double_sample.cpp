// Expand a deterministic eight-ray sample in the original columns.
#include <atomic>
#include <random>
#define SELECTOR_MATRIX_TEST
#include "check_double_shift.cpp"

namespace {
using Z=__int128_t;
constexpr int M=8;
constexpr int L=6,D=9,C=D+L+2,A=1<<L,H=A/2,N=1<<(D-L),S=N+2;
constexpr int J2=2,Q2=1<<(J2-1),s2=4,B=1<<s2;
vector<Entry> full;
array<Edge,M> edges[2];
array<int,M*(M+1)/2> rayX,rayY;
vector<I> weights;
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

size_t id(int a,int u,int h,int bit,int d,int l,int x,int y) {
    return ((((((a*S+u)*H+h)*2+bit)*(Q2+1)+d)*2+l)*M+x)*M+y;
}
int J(int x) { return (M-x)%M; }
void put(int a,int u,int h,int bit,int d,int l,int x,int y,Entry q) {
    auto& v=full.at(id(a,u,h,bit,d,l,x,y));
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

// Realize every tuple using actual shifts at c=17 and s=4 with v=1.
// The top bit of U is zero, so the low bit of Yb supplies the free flip.
void compare(int a,int u,int h,int slot,int b,int choice,int p,Wide lhs,Wide rhs,bool pass) {
    int x=rayX[p],y=rayY[p],l=slot%2,d=slot/2%(Q2+1),bit=slot/2/(Q2+1);
    int mu=choice/2,Yb=choice%2,sigma=min(1,d),U=d-sigma+bit*Q2+(mu<<J2);
    int w=1+B,Y=sigma+U+B*Yb;
    int s=min(2,u),t=u-s+(a<<(D-L))+(b<<D)+(l<<(C-1));
    int high=l;
    for(int j=0;j<L-1;++j) {
        high^=(h>>j)&1;
        t+=high<<(C-2-j);
    }
    auto label=[](int v,int j) {
        int w=0;
        for(int r=0;r<L;++r) w+=(((v>>(j-r))^(v>>(j-r-1)))&1)<<r;
        return w;
    };
    require(t/N%A==a && s+t%N==u && label(t,C-1)%H==h && t/(1<<D)%2==b);
    require(sigma+U%Q2==d && U/Q2%2==bit && (U>>J2)==mu && U<B/2);
    Entry v=full[id(a,u,h,bit,d,l,x,y)];
    auto change=[](int x,int j){return ((x>>j)^(x>>(j-1)))&1;};
    constexpr I base=DoubleShift::scale,loss=base-DoubleShift::discount;
    static_assert(0<=loss && loss<base);
    I weight=weights[label(t,D)];
    if(change(U,J2)) weight-=(weight*loss+base-1)/base;
    // Independently round the rational target by subtracting a ceiling.
#if defined(SELECTOR_RANK22)
    constexpr I scale=10000*2583,delta=scale-248152*104;
#elif defined(SELECTOR_NINETEENTH)
    constexpr I scale=10000*2583,delta=scale-248162*104;
#elif defined(SELECTOR_EIGHTEENTH)
    constexpr I scale=10000*2583,delta=scale-248169*104;
#elif defined(SELECTOR_FOURTEENTH)
    constexpr I scale=10000*2583,delta=scale-248212*104;
#elif defined(SELECTOR_THIRTEENTH)
    constexpr I scale=400*2583,delta=scale-9929*104;
#elif defined(SELECTOR_TWELFTH)
    constexpr I scale=611*2583,delta=scale-15170*104;
#elif defined(SELECTOR_ELEVENTH)
    constexpr I scale=926*2583,delta=scale-22991*104;
#else
    constexpr I scale=20000*2583,delta=scale-496611*104;
#endif
    I den=weight-(delta*weight+scale-1)/scale;
    require(rhs.a==Z(2583)*v.a*den && rhs.b==Z(2583)*v.b*den && rhs.c==Z(2583)*v.c*den);

    array<Z,3> out{};
    for(int i:{0,1}) for(int j:{0,1}) for(int k:{0,1}) {
        if((s+t-i+j+k)%2) continue;
        int carry=(s+t%2-i+j+k)/2;
        int target=(s+t+(Y<<C)-i+j+(1+(w<<C))*k)/2;
        require(carry>=0 && carry<=2 && target>=carry);
        int T=(target-carry)%(1<<C),next=(target-carry)>>C;
        int sigma2=(sigma+U%2+k)/2,V=(next-sigma2)%B;
        require(next>=sigma2 && 2*next+(T>>(C-1))==Y+w*k);
        require(V==U/2+((Yb+k)%2)*(B/2) && next==sigma2+V+B*((Yb+k)/2));
        int incoming=label(T,C-1);
        I arrival=weights[incoming];
        if(change(V,s2-1)) arrival-=arrival*loss/base;
        auto src=&full.at(id(T/N%A,carry+T%N,incoming%H,V/Q2%2,sigma2+V%Q2,T>>(C-1),0,0));
        auto image=project(src,edges[i][x],edges[j][y]);
        // Substitute A_k applied to (1,0), (0,1) and (1,1).
        for(int r:{1,2,3}) {
            int X=r&1,B=r>>1;
            int X1=k ? B-2*X : X,Y1=k ? B : X-2*B;
            out[r-1]+=Z(arrival)*(image[0]*X1*X1+2*image[1]*X1*Y1+image[2]*Y1*Y1);
        }
    }
    require(out[0]==lhs.a && out[1]==lhs.c && out[2]==Z(lhs.a)+2*lhs.b+lhs.c);
    Z d0=rhs.a-104*out[0],d2=rhs.c-104*out[1],d1=rhs.b-52*(out[2]-out[1]-out[0]);
    require(pass==(d0>0 && d2>0 && d0*d2>d1*d1));
    passes+=pass;
    ++checks;
}

}

int main() {
    vector<int> ticks={0,138,360,540,720};
    check_grid(ticks);
    check_grid({0,180,288,360,432,480,540,617,720});
    check_grid(nodes(64,false)[0]);
#ifdef SELECTOR_RANK22
    check_grid(double22_grid());
#endif
    DoubleShift q(ticks);
    static_assert(q.L==L && q.D==D && q.n==N && q.S==S && q.A==A && q.H==H);
    static_assert(q.J==J2 && q.Q2==Q2 && q.B2==Q2+1);
    weights=q.w;
    require(weights.size()==A);
    for(int i:{0,1}) {
        auto map=build(ticks,i,false);
        copy(map.begin(),map.end(),edges[i].begin());
    }
    mt19937_64 rng(2097643);
    full.resize(size_t(A)*S*H*4*(Q2+1)*M*M);
    vector<Entry> f;
    f.reserve(q.size());
    for(int a=0;a<A/2;++a) for(int u=0;u<S;++u) for(int h=0;h<H;++h)
    for(int bit:{0,1}) for(int d=0;d<=Q2;++d) for(int l:{0,1}) {
        // Complement sigma and the entire word U.
        int sigma=min(1,d),V=B-1-(d-sigma+bit*Q2);
        int reflected=(1-sigma)+V%Q2,other=V/Q2%2;
        int p=0;
        for(int y=0;y<M;++y) for(int x=0;x<=y;++x,++p) {
            rayX[p]=x;
            rayY[p]=J(y);
            auto diag=[&]()->int32_t {return unit/2+1+rng()%(unit/2);};
            Entry v{diag(),int32_t(rng()%unit)-int32_t(unit/2),diag()};
            if((rng()&31)==0) v={unit,int32_t((rng()&1) ? unit-1 : 1-unit),unit};
            f.push_back(v);
            Entry t{v.c,v.b,v.a};
            put(a,u,h,bit,d,l,x,J(y),v);
            put(a,u,h,bit,d,l,y,J(x),v);
            put(A-1-a,S-1-u,h,other,reflected,1-l,J(x),y,t);
            put(A-1-a,S-1-u,h,other,reflected,1-l,J(y),x,t);
        }
    }
    for(auto v:full) require(v.a && v.c);
    require(f.size()==q.size());
    q.apply(f,nullptr);
    require(8*f.size()==size_t(checks) && passes>0 && passes<checks);
    cout<<checks<<" comparisons matched, "<<passes<<" positive and "
        <<checks-passes<<" failed the strict inequality"<<endl;
}
