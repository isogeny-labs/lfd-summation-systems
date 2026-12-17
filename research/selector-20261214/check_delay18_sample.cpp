// Check every eight-ray maximum by expanding the original target recurrence.
// Also audit the interpolation coefficients on all production grids.
#define SELECTOR_QUADRATIC
#define SELECTOR_SMALL_TEST
#include "check_adaptive.cpp"

namespace {
using I=int64_t;
constexpr int M=8;
void require(bool ok) {
    if(!ok) throw logic_error("delayed scalar sample");
}
Long ceil_div(Long a,Long b) { return a/b+(a%b!=0); }

// At each claimed edge reconstruct the column image on the signed square.
// The right endpoint at the seam must be kept before identifying opposite rays.
void audit(const vector<Edge>& map,vector<int> ticks,int bit,bool squared) {
    int m=int(map.size());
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
    for(int i=0;i<m;++i) {
        auto [l,r,u,v]=map.at(i);
        require(l>=0 && l<m && r==(l+1)%m);
        auto [x,y,n]=rays[i];
        auto [a,b,s]=rays[l];
        auto [c,d,t]=rays[l+1];
        I X=bit ? y-2*x : x,Y=bit ? y : x-2*y;
        I D=(a*d-b*c)*n,U=(X*d-Y*c)*s,V=(a*Y-b*X)*t;
        if(U<0) { U=-U; V=-V; }
        require(D>0 && U>0 && V>=0);
        auto upward=[&](I num) {
            __int128 k=__int128(Q)*num;
            return Long(k/D+(k%D!=0));
        };
        Long left=upward(U),right=upward(V),sum=left+right;
        require(sum<=3*Q);
        if(squared) {
            left=ceil_div(left*sum,Q);
            right=ceil_div(right*sum,Q);
        }
        require(left==u && right==v && u+v<=(squared ? 9 : 3)*Q);
    }
}

// Explicit evaluation with a separate ceiling after each of the three axes.
Long image(const Word* f,Edge x,Edge y,Edge z) {
    auto blend=[](Edge e,Long a,Long b){return ceil_div(e.u*a+e.v*b,Q);};
    auto linear=[&](int i) {
        auto square=[&](int j) {
            auto row=f+(i*M+j)*M;
            return blend(z,row[z.l],row[z.r]);
        };
        return blend(y,square(y.l),square(y.r));
    };
    return blend(x,linear(x.l),linear(x.r));
}

// For ±p modulo half, separate the first deviation from later ones.
void ordinary_lift(int p,int half,int entries,int rays=48) {
    int modulus=2*half,rep=half-p;
    for(int t=1;t<4096;t+=2) {
        bool early=t%modulus==rep || t%modulus==modulus-rep;
        bool late=t%modulus==p || t%modulus==modulus-p;
        require(!(early && late));
        require((t%half==p || t%half==half-p)==(early || late));
    }
    Ordinary op(M,modulus,rep);
    require(op.states==half && Long(op.states)*rays*rays*rays==entries);
    vector<Word> f(static_cast<size_t>(op.states)*op.U),out(f.size());
    for(Long i=0;i<f.size();++i) f[i]=Word((i*7919+i*i*17+23)%scale+1);
    op.apply(f.data(),out.data());
    Long branches=0;
    for(int state=0;state<half;++state) {
        array<Long,M*M*M> best{};
        for(int b:{0,1}) {
            array<Long,M*M*M> sum{};
            int target=state+half*b+modulus*7;
            for(int i:{0,1}) for(int j:{0,1}) for(int k:{0,1}) {
                int raw=target-i+j+(rep+modulus*3)*k;
                if(raw%2) continue;
                auto row=f.data()+(raw/2%half)*op.U;
                for(int x=0;x<M;++x) for(int y=0;y<M;++y) for(int z=0;z<M;++z)
                    sum[(x*M+y)*M+z]+=image(row,op.linear[i][x],op.linear[j][y],op.square[k][z]);
                ++branches;
            }
            for(int r=0;r<op.U;++r) best[r]=max(best[r],sum[r]);
        }
        for(int r=0;r<op.U;++r) require(out[state*op.U+r]==best[r]);
    }
    require(branches==8*Long(half));
    cout<<rep<<" mod "<<modulus<<", "<<branches<<" expanded branches, "<<f.size()
        <<" integer maxima matched"<<endl;
}

void run(int p,int q,int D,vector<Long> weights,int rays,Long production_size) {
    Delayed op(p,q,D,weights,M);
    int L=0;
    while((size_t(1)<<L)<weights.size()) ++L;
    int A=1<<L,H=A/2,n=1<<(D-L),S=n+p+2*q-1,states=A*S*H;
    require(int(weights.size())==A && op.states==states && op.U==M*M*M);
    require(Long(states)*rays*rays*rays==production_size);
    auto label=[&](int t,int j) {
        int value=0;
        for(int l=j-L+1;l<=j;++l) value=2*value+(((t>>l)^(t>>(l-1)))&1);
        return value;
    };
    auto id=[&](int s,int t,int c) {
        int a=t/n%A,d=s+t%n+q-1,h=label(t,c-1)%H;
        require(0<=t && t<(1<<c) && 1-q<=s && s<=p+q && 0<=d && d<S);
        return (a*S+d)*H+h;
    };

    // Use all t including the shortest possible delay, and both extreme
    // carries. Sign and higher bits of w must not affect the stored child.
    Long overlaps=0;
    for(int c=D+1;c<=D+L+1;++c) {
        int B=1<<c;
        for(int t=0;t<B;++t) for(int s:{1-q,p+q}) for(int Y:{0,1}) {
            int a=t/n%A,u=s+t%n,b=t/(1<<D)%2,g=Y^(t>>(c-1)),h=label(t,c-1)%H;
            require(label(t,D)==op.old(a+A*b));
            for(int w:{-3,5}) for(int i:{0,1}) for(int k:{0,1}) {
                int j=(u+i+k+2*q)%2,raw=s+t+B*Y-q*i+q*j+(p+B*w)*k;
                require(raw%2==0);
                int carry=(s+t%2-q*i+q*j+p*k)/2,T=((raw/2-carry)%B+B)%B;
                int next=(u-q*i+q*j+p*k)/2+(n/2)*(a%2)+q-1;
                int incoming=2*h+(g^k);
                require(id(carry,T,c)==((a/2+H*b)*S+next)*H+incoming%H);
                require(label(T,c-1)==incoming);
                for(int l=D;l<c-1;++l) require(label(T,l)==label(t,l+1));
                ++overlaps;
            }
        }
    }

    vector<Word> f(static_cast<size_t>(states)*op.U),out(f.size());
    for(Long i=0;i<f.size();++i) f[i]=Word((i*7919+i*i*17+23)%scale+1);
    op.apply(f.data(),out.data());

    // At c=D+L+2 bit D+1 separates the departing and arriving windows,
    // so every state and pair of predictions can be realized directly.
    int c=D+L+2,B=1<<c;
    Long branches=0;
    for(int state=0;state<states;++state) {
        int a=state/(S*H),u=state/H%S+1-q,h=state%H,s=min(u,p+q);
        array<Long,M*M*M> best{};
        for(int b:{0,1}) for(int g:{0,1}) {
            int t=u-s+n*a+(b<<D),bit=0;
            for(int j=0;j<L-1;++j) {
                bit^=(h>>j)&1;
                t+=bit<<(c-2-j);
            }
            require(id(s,t,c)==state && (t>>D)%2==b);
            array<Long,M*M*M> sum{};
            int terms=0;
            for(int i:{0,1}) for(int j:{0,1}) for(int k:{0,1}) {
                int raw=s+t+B*g-q*i+q*j+(p+5*B)*k;
                if(raw%2) continue;
                int carry=(s+t%2-q*i+q*j+p*k)/2,T=(raw/2-carry)%B;
                auto row=f.data()+id(carry,T,c)*op.U;
                Long weight=weights[label(T,c-1)];
                for(int l=D;l<c-1;++l) require(label(T,l)==label(t,l+1));
                for(int x=0;x<M;++x) for(int y=0;y<M;++y) for(int z=0;z<M;++z)
                    sum[(x*M+y)*M+z]+=weight*image(row,op.linear[i][x],op.linear[j][y],op.square[k][z]);
                ++terms;
                ++branches;
            }
            require(terms==4);
            for(int r=0;r<op.U;++r)
                best[r]=max(best[r],ceil_div(sum[r],weights[label(t,D)]));
        }
        for(int r=0;r<op.U;++r) require(out[state*op.U+r]==best[r]);
    }
    cout<<p<<"/"<<q<<" at D="<<D<<", "<<states<<" states, "<<overlaps
        <<" overlap checks, "<<branches<<" expanded branches, "<<f.size()
        <<" integer maxima matched"<<endl;
}
}

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--rank22") {
        Mesh op(96);
        auto grid=nodes(96,false);
        for(int bit:{0,1}) {
            audit(op.linear[bit],grid[0],bit,false);
            audit(op.square[bit],grid[1],bit,true);
        }
        ordinary_lift(64-41,64,56623104,96);
        ordinary_lift(64-45,64,56623104,96);
        ordinary_lift(512-171,512,452984832,96);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--twist129") {
        run(129,1,8,{10000000,9930000},64,135266304);
        return 0;
    }
    bool next=argc==2 && string(argv[1])=="--nineteenth";
    require(argc==1 || next);
    array<int,6> counts{};
    for(int t=1;t<8192;t+=2) {
        auto pm=[&](int p,int q,int m){ return (q*t-p)%m==0 || (q*t+p)%m==0; };
        int hits=0,i=0;
        for(bool match:{pm(9,1,128),pm(43,1,256),pm(123,1,256),
                        pm(5,1,256),pm(11,1,512),pm(1,3,1024)}) {
            counts[i++]+=match;
            hits+=match;
        }
        require(hits<=1);
    }
    require(counts==array<int,6>{128,64,64,64,32,16});
    cout<<"368 disjoint sign classes mod 16384"<<endl;
    for(int rays:{8,48,64,96,128}) {
        if(!next && rays==128) continue;
        Mesh op(rays);
        auto grid=nodes(rays,false);
        for(int bit:{0,1}) {
            audit(op.linear[bit],grid[0],bit,false);
            audit(op.square[bit],grid[1],bit,true);
        }
        cout<<rays<<" rays, "<<4*rays<<" stencils checked"<<endl;
    }
    if(next) {
        run(63,1,8,{10000000,9900000},96,339738624);
        run(11,1,8,{10000000,9900000},128,587202560);
        run(5,1,7,{10000000,9859449,9947682,9911304},128,637534208);
        ordinary_lift(11,512,56623104);
        run(11,1,9,{10000000,9900000},96,474218496);
        ordinary_lift(5,256,28311552);
        run(5,1,8,{10000000,9859449,9947682,9911304},96,495452160);
        return 0;
    }
    run(9,1,6,{10000000,9910000},64,22020096);
    run(43,1,7,{10000000,9910000},64,56623104);
    ordinary_lift(5,128,14155776);
    run(5,1,7,{10000000,9859449,9947682,9911304},96,268959744);
    run(11,1,8,{10000000,9900000},96,247726080);
    run(1,3,9,{10000000,9876766,9948135,9928259},96,948436992);
}
