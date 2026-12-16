// Expand a deterministic eight-ray sample in the original columns.
#include <atomic>
#include <random>
#define SELECTOR_MATRIX_TEST
#include "check_high.cpp"

namespace {
// Only High::apply may be used by this sample.
[[maybe_unused]] void compare(int,int,int,int,int,int,int,Wide,Wide,bool) {
    throw logic_error("unexpected base transfer");
}
using Z=__int128_t;
constexpr int M=8;
constexpr int L=5,D=8,C=D+L+2,A=1<<L,H=A/2,N=1<<(D-L),S=N+2;
int R,normalized;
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

size_t id(int a,int u,int h,int P,int l,int x,int y) {
    return (((((a*S+u)*H+h)*R+P)*2+l)*M+x)*M+y;
}
int J(int x) { return (M-x)%M; }
void put(int a,int u,int h,int P,int l,int x,int y,Entry q) {
    auto& v=full.at(id(a,u,h,P,l,x,y));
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

// Realize every packed tuple with normalized w and c=D+L+2. One free bit
// t_(D+1) separates the departing and incoming windows.
void compare_high(int depth,int a,int u,int h,int slot,int b,int mu,int p,Wide lhs,Wide rhs,bool pass) {
    require(R==(1<<depth));
    int x=rayX[p],y=rayY[p],P=slot/2,l=slot%2,w=normalized;
    int s=min(2,u),t=u-s+(a<<(D-L))+(b<<D)+(l<<(C-1)),Y=P+R*mu;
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
    Entry v=full[id(a,u,h,P,l,x,y)];
    I weight=weights[label(t,D)];
    // Independently round the rational target by subtracting a ceiling.
    bool lift=w!=R+1;
#ifdef SELECTOR_RANK22
    constexpr I cap=248152;
#elif defined(SELECTOR_NINETEENTH)
    constexpr I cap=248162;
#elif defined(SELECTOR_EIGHTEENTH)
    constexpr I cap=248169;
#else
    constexpr I cap=248212;
#endif
    I scale=(lift ? 10000 : 20000)*2583,delta=scale-(lift ? cap : 496611)*104;
    I den=weight-(delta*weight+scale-1)/scale;
    require(rhs.a==Z(2583)*v.a*den && rhs.b==Z(2583)*v.b*den && rhs.c==Z(2583)*v.c*den);

    array<Z,3> out{};
    for(int i:{0,1}) for(int j:{0,1}) for(int k:{0,1}) {
        if((s+t-i+j+k)%2) continue;
        int carry=(s+t%2-i+j+k)/2;
        int target=(s+t+(Y<<C)-i+j+(1+(w<<C))*k)/2;
        int T=(target-carry)%(1<<C),next=(target-carry)>>C;
        int incoming=label(T,C-1);
        require(carry>=0 && carry<=2 && target>=carry);
        auto src=&full.at(id(T/N%A,carry+T%N,incoming%H,next%R,T>>(C-1),0,0));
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

template<int depth,int W=(1<<depth)+1> void run() {
    vector<int> ticks={0,138,360,540,720};
    check_grid(ticks);
    check_grid({0,180,288,360,432,480,540,617,720});
#if defined(SELECTOR_NINETEENTH) || defined(SELECTOR_RANK22)
    check_grid(grid13);
    check_grid(nodes(64,false)[0]);
    check_grid(grid5);
#endif
    normalized=W;
    if(W!=(1<<depth)+1) {
        int rays=W==5 ? (depth==3 ? 96 : 36) : 48;
        check_grid(nodes(rays,false)[0]);
    }
    High<depth,W> q(ticks);
    static_assert(q.L==L && q.D==D && q.n==N && q.S==S && q.A==A && q.H==H);
    R=1<<depth;
    weights=q.w;
    require(weights.size()==A);
    for(int i:{0,1}) {
        auto map=build(ticks,i,false);
        copy(map.begin(),map.end(),edges[i].begin());
    }
    mt19937_64 rng(2097643);
    full.resize(size_t(A)*S*H*(2*R)*M*M);
    vector<Entry> f;
    f.reserve(q.size());
    for(int a=0;a<A/2;++a) for(int u=0;u<S;++u) for(int h=0;h<H;++h)
    for(int P=0;P<R;++P) for(int l:{0,1}) {
        // Complement s,t and replace Y by w-1-Y modulo R.
        int reflected=(R+W-1-P)%R;
        int p=0;
        for(int y=0;y<M;++y) for(int x=0;x<=y;++x,++p) {
            rayX[p]=x;
            rayY[p]=J(y);
            auto diag=[&]()->int32_t {return unit/2+1+rng()%(unit/2);};
            Entry v{diag(),int32_t(rng()%unit)-int32_t(unit/2),diag()};
            if((rng()&31)==0) v={unit,int32_t((rng()&1) ? unit-1 : 1-unit),unit};
            f.push_back(v);
            Entry t{v.c,v.b,v.a};
            put(a,u,h,P,l,x,J(y),v);
            put(a,u,h,P,l,y,J(x),v);
            put(A-1-a,S-1-u,h,reflected,1-l,J(x),y,t);
            put(A-1-a,S-1-u,h,reflected,1-l,J(y),x,t);
        }
    }
    for(auto v:full) require(v.a && v.c);
    require(f.size()==q.size());
    q.apply(f,nullptr);
    require(4*f.size()==size_t(checks) && passes>0 && passes<checks);
    cout<<depth<<" high bits, "<<checks<<" comparisons matched, "<<passes<<" positive and "
        <<checks-passes<<" failed the strict inequality"<<endl;
}
}

int main(int argc,char** argv) {
    if(argc!=2) throw logic_error("expected high-bit count");
    string arg=argv[1];
    if(arg=="compare129") {
        check_grid(delay15_grid());
        auto ticks=endpoint_grid();
        require(ticks.size()==145);
        check_grid(ticks);
        ticks=outer_endpoint_grid();
        require(ticks.size()==65);
        check_grid(ticks);
        return 0;
    }
    if(arg=="centers18") {
        for(int m:{96,128,240,288}) {
            auto ticks=center_grid(m);
            require(int(ticks.size())==m/2+1);
            check_grid(ticks);
        }
        return 0;
    }
    if(arg=="3") run<3>();
    else if(arg=="4") run<4>();
    else if(arg=="5") run<5>();
    else if(arg=="6") run<6>();
    else if(arg=="lift5") run<3,5>();
    else if(arg=="lift13") run<3,13>();
    else if(arg=="lift5mod32") run<4,5>();
    else if(arg=="lift21mod32") run<4,21>();
    else throw logic_error("expected 3 through 6, lift5, lift13, lift5mod32, lift21mod32, centers18 or compare129");
}
