// Optimized rays for the fourth through eighth comparisons. See fourth_slope.md.
// The generating iterations use floats. Only integer upper tests can pass.
#include <algorithm>
#include <array>
#include <cstdint>
#include <cmath>
#include <iostream>
#include <stdexcept>
#include <vector>
#include <string>
#include <type_traits>

using namespace std;
using Word=uint32_t;
using Long=uint64_t;
constexpr Long Q=1ULL<<25;
constexpr Word scale=10000000;
constexpr int limit=24869500;

struct Ray { int x,y,length; };
int det(Ray a,Ray b) {return a.x*b.y-a.y*b.x;}
using Grid=vector<vector<int>>;

// Half of each square arc, including the first corner and the midpoint.
// Reflect in x=y to complete the arc. Axes 0,1 share the first grid.
vector<int> outer_endpoint_grid();

Grid nodes(int count,bool refined) {
    if (count==128 && !refined) return {outer_endpoint_grid(), {
        0,28,57,88,105,120,144,160,180,206,226,240,254,270,
        278,288,293,300,308,316,323,331,344,347,353,360,367,374,
        385,391,395,400,406,412,423,432,438,443,450,458,466,473,
        480,487,494,504,514,524,531,540,554,566,576,587,600,607,
        617,630,640,649,658,670,691,706,720}};
    if (count==48 && refined) return {{
        0,108,148,180,236,270,295,328,360,390,408,420,433,450,454,480,510,525,540,573,600,625,660,666,720}, {
        0,58,120,180,240,270,294,324,344,360,374,390,420,432,450,467,480,506,540,576,600,624,660,691,720}};
    switch(count) {
#ifdef SELECTOR_SMALL_TEST
    case 8: return {{0,138,360,540,720},{0,180,360,565,720}};
#endif
    case 36: return {{
        0,1,2,154,160,216,272,288,312,360,398,440,480,528,560,602,617,643,720}, {
        0,70,78,131,160,206,257,288,338,360,400,443,480,520,554,617,640,681,720}};
    case 48: return {{
        0,1,2,108,120,150,180,216,236,270,295,327,360,390,420,450,480,510,540,573,600,625,660,666,720}, {
        0,94,103,108,120,152,180,206,240,270,294,328,360,390,420,450,480,510,540,576,600,624,660,666,720}};
    case 64: return {{
        0,77,115,136,180,216,241,270,285,300,318,338,360,380,394,405,420,432,440,450,462,480,500,518,540,560,577,600,614,630,652,680,720}, {
        0,40,77,120,154,180,216,240,273,288,315,339,349,360,370,381,396,420,440,450,470,480,500,522,540,560,576,600,617,648,678,700,720}};
    case 96: return {{
        0,60,102,120,147,180,210,236,253,270,277,288,298,313,324,331,341,344,360,374,377,390,397,406,413,422,432,442,450,457,466,480,495,508,514,525,540,556,573,585,600,615,628,646,660,670,687,690,720}, {
        0,28,58,98,120,152,180,206,240,270,288,294,308,322,331,344,353,360,367,374,385,391,400,412,423,432,441,450,456,466,473,480,487,495,506,514,527,540,554,576,600,617,624,640,658,670,691,706,720}};
    case 72: return {{
        0,1,2,77,78,80,135,144,160,180,202,216,245,258,273,300,318,338,360,380,400,420,440,461,480,500,520,540,560,580,600,630,640,652,680,681,720}, {
        0,1,62,72,80,120,140,144,160,180,206,221,240,273,288,300,315,341,360,380,396,420,440,463,480,500,522,540,560,576,600,617,630,648,680,686,720}};
    default: throw logic_error("grid");
    }
}

// Nonuniform 128- and 288-ray meshes for the endpoint comparisons at 129.
vector<int> outer_endpoint_grid() {
    return {
        0,27,49,60,83,114,135,163,180,199,219,236,
        248,272,286,300,307,318,327,333,342,346,353,360,
        367,373,376,384,388,394,401,412,419,429,437,445,
        450,454,460,468,474,480,486,492,495,502,512,520,
        532,540,550,562,570,582,602,615,630,638,652,663,
        673,687,694,706,720};
}

vector<int> endpoint_grid() {
    return {
        0,8,12,27,31,42,52,60,74,80,90,103,
        108,120,132,147,159,163,170,180,195,204,209,216,
        226,232,240,248,253,260,270,278,283,288,293,298,
        301,308,314,320,324,328,334,339,343,344,346,349,
        352,354,356,358,360,362,363,367,368,370,373,376,
        379,382,387,390,393,397,400,404,408,412,416,420,
        424,427,432,437,442,446,450,454,458,460,462,466,
        468,470,473,474,477,478,480,482,483,486,487,490,
        493,495,499,501,504,508,510,514,518,520,525,530,
        532,535,540,548,553,556,560,566,570,576,582,586,
        592,600,607,612,616,618,623,628,631,639,647,654,
        660,666,675,682,688,690,694,699,704,706,714,716,
        720};
}

// The grid search used the one-slot transfer as a heuristic.
vector<int> delay15_grid() {
    return {
        0,27,49,60,67,83,96,106,114,125,135,151,
        163,180,195,206,219,232,240,252,257,268,275,282,
        288,294,300,307,312,318,321,327,333,338,342,346,
        352,353,360,367,373,376,380,384,388,392,394,398,
        401,405,411,414,419,423,427,432,437,441,446,450,
        454,457,460,464,467,469,474,480,486,487,492,495,
        497,502,506,512,516,520,526,532,540,548,554,562,
        570,576,586,594,600,604,611,617,623,630,638,644,
        652,656,664,673,680,687,694,706,720};
}

vector<int> double22_grid() {
    return {
        0,52,78,115,143,180,216,241,257,270,285,300,
        318,337,346,360,373,380,394,405,420,432,440,450,
        461,468,480,493,500,512,523,540,560,577,600,614,
        630,652,680,694,720};
}

// Linear grids for the fixed centers in restricted18.md.
vector<int> center_grid(int m) {
    if(m==96) return nodes(96,false)[0];
    if(m==128) return {
        0,60,75,90,108,120,132,147,161,180,209,225,
        240,249,270,288,298,309,320,328,334,339,344,360,
        375,379,384,390,393,400,408,412,420,432,437,442,
        450,455,462,466,480,495,499,504,510,516,520,525,
        531,540,556,566,576,583,600,616,628,640,654,660,
        666,675,682,690,720};
    if(m!=240 && m!=288) throw logic_error("center grid");
    vector<int> ticks;
    for(int t=0;t<=720;t+=1440/m) ticks.push_back(t);
    return ticks;
}

struct Edge {int l,r; Long u,v;};

vector<Edge> build(vector<int> indices,int bit,bool squared) {
    if (indices.front()!=0 || indices.back()!=720 ||
        find(indices.begin(),indices.end(),360)==indices.end())
        throw logic_error("missing basis direction");
    for (int i=int(indices.size())-2;i>=0;--i)
        indices.push_back(1440-indices[i]);
    vector<Ray> rays;
    for (int t:indices) {
        int x=t<720 ? 360 : 1080-t;
        int y=t<720 ? t-360 : 360;
        Long norm=10000LL*(x*x+y*y)-8769LL*x*y;
        int l=int(sqrt(double(norm)));
        if (l<1 || Long(l)*l>norm || Long(l+1)*(l+1)<=norm)
            throw logic_error("ray length");
        rays.push_back({x,y,l});
    }
    int m=int(indices.size())-1;
    // The fixed-center verifier also uses finer linear grids.
    if (m>(squared ? 128 : 288)) throw logic_error("grid size");
    vector<Edge> result;
    for (int i=0;i<m;++i) {
        auto [x,y,l]=rays[i];
        Ray p{bit ? y-2*x : x,bit ? y : x-2*y,l};
        if (p.x+p.y<0 || (p.x+p.y==0 && p.x<0)) {
            p.x=-p.x; p.y=-p.y;
        }
        for (int j=0;j<m;++j) {
            Ray a=rays[j], b=rays[j+1];
            int D=det(a,b), U=det(p,b), V=det(a,p);
            if (D<=0) throw logic_error("unordered rays");
            if (U<=0 || V<0) continue;
            // Real rays are divided by their own positive integer lengths.
            Long den=Long(D)*l;
            Long u=(Q*U*a.length+den-1)/den;
            Long v=(Q*V*b.length+den-1)/den;
            if (u+v>3*Q) throw logic_error("large edge");
            if (squared) {
                Long sum=u+v;
                u=(u*sum+Q-1)/Q;
                v=(v*sum+Q-1)/Q;
            }
            if (u+v>(squared ? 9 : 3)*Q) throw logic_error("coefficient");
            result.push_back({j,(j+1)%m,u,v});
        }
        if (result.size()!=size_t(i+1)) throw logic_error("cone");
    }
    return result;
}

struct Mesh {
    int M,U;
    array<vector<Edge>,2> linear,square;
    explicit Mesh(int m,bool refined=false):M(m),U(m*m*m){
        Grid grid=nodes(m,refined);
        for (int b:{0,1}) {
            linear[b]=build(grid[0],b,false);
            square[b]=build(grid[1],b,true);
            if (int(linear[b].size())!=m || int(square[b].size())!=m)
                throw logic_error("grid size");
        }
    }
    template<class T>
    void axis(const T* src,T* dest,int block,int bit,bool add=false) const {
        const auto& map=block==1 ? square[bit] : linear[bit];
        if constexpr(is_same_v<T,float>) {
            if (block==1) {
                for(int j=0;j<U;j+=M) for(int p=0;p<M;++p) {
                    auto [l,r,u,v]=map[p];
                    dest[j+p]=float(double(u)/Q)*src[j+l]+float(double(v)/Q)*src[j+r];
                }
                return;
            }
        }
        for (int j=0;j<U;j+=M*block) for (int p=0;p<M;++p) {
            auto [l,r,u,v]=map[p];
            auto a=src+j+l*block,b=src+j+r*block;
            auto out=dest+j+p*block;
            for (int s=0;s<block;++s) {
                if constexpr(is_same_v<T,float>) {
                    out[s]=(add?out[s]:0)+float(double(u)/Q)*a[s]+float(double(v)/Q)*b[s];
                } else {
                    out[s]=(add?out[s]:0)+Word((u*a[s]+v*b[s]+Q-1)/Q);
                }
            }
        }
    }
    template<class T>
    void term(const T* src,T* dest,T* tmp,T* aux,int i,int j,int k) const {
        axis(src,tmp,1,k);
        axis(tmp,aux,M,j);
        axis(aux,dest,M*M,i,true);
    }
};

struct Ordinary: Mesh {
    int states,r;
    Ordinary(int rays,int modulus,int unit): Mesh(rays),states(modulus/2),r(unit){
        if (modulus<4 || modulus>4096 || (modulus&(modulus-1)) ||
            r%2!=1 || r<=0 || r>=states) throw logic_error("parameters");
    }
    template<class T>
    void apply(const T* f,T* g) const {
#ifdef _OPENMP
        #pragma omp parallel for
#endif
        for (int d=0;d<states;++d) {
            vector<T> tmp(U),aux(U),sum(U);
            T* out=g+size_t(d)*U;
            for(int b:{0,1}) {
                fill(sum.begin(),sum.end(),0);
                for(int i:{0,1}) for(int k:{0,1}) {
                    int j=(d+i+k)%2;
                    int target=(d+b*states-i+j+r*k+2*states)%(2*states)/2;
                    term(f+size_t(target)*U,sum.data(),tmp.data(),aux.data(),i,j,k);
                }
                for(int s=0;s<U;++s) out[s]=b?max(out[s],sum[s]):sum[s];
            }
        }
    }
};

template<class Op> void check(const Op& op,int steps,Long cap=limit) {
    size_t n=size_t(op.U)*op.states;
    vector<float> a(n,1),b(n);
    for(int t=0;t<steps;++t) {
        op.apply(a.data(),b.data());
        if (n>1000000000 && (t+1)%8==0) {
            double peak=0;
            for (size_t j=0;j<n;j+=1531) peak=max(peak,double(b[j])/a[j]);
            cout<<" trial "<<t+1<<" sampled ratio "<<peak<<endl;
        }
        for (auto& x:b) x*=0.04f;
        a.swap(b);
    }
    float top=*max_element(a.begin(),a.end());
    vector<float>().swap(b);
    vector<Word> f(n);
    for(size_t i=0;i<n;++i) {
        double y=double(a[i])*scale/top;
        if (!(1<=y && y<=scale)) throw logic_error("candidate");
        f[i]=Word(y);
    }
    vector<float>().swap(a);
    vector<Word> g(n);
    op.apply(f.data(),g.data());
    Long upper=0;
    for(size_t i=0;i<n;++i) {
        if (!f[i] || f[i]>scale) throw logic_error("candidate size");
        upper=max(upper,Long(1000000)*g[i]/f[i]+1);
    }
    cout<<" nodes "<<n<<" bound "<<upper<<"/1000000"<<endl;
    if (upper>cap) throw logic_error("upper bound failed");
}

// qr=p+2^c w. The table stores a, u (offset by q-1), h in this order.
// Two h values share the same children, so compute their sums only once.
struct Delayed: Mesh {
    vector<Long> W;
    int p,q,A,H,n,S,states;
    Delayed(int num,int den,int D,vector<Long> weights,int rays=48):
        Mesh(rays,num==1 && den==1),W(weights),p(num),q(den),A(int(W.size())),H(A/2),
        n((1<<D)/A),S(n+p+2*q-1),states(A*S*H) {
        // A 36-ray, one-change endpoint table fits with up to 32772 states.
        // Each of the two live arrays has fewer than 1.53 billion entries.
        int max_states=(rays==36 && A==2) ? 32772 : 12288;
        if (A<2 || A>64 || (A&(A-1)) || n<2 || states>max_states)
            throw logic_error("memory");
        for (auto w:W) if (w<9500000 || w>10000000) throw logic_error("weight");
    }
    int old(int bits) const {
        int index=0;
        for(int j=A,t=1;j>=2;j/=2,t*=2)
            if (bool(bits&j)!=bool(bits&(j/2))) index+=t;
        return index;
    }
    template<class T>
    void apply(const T* f,T* g) const {
        constexpr bool pilot=is_same_v<T,float>;
        int span=max(1,H/2);
        int count=(pilot ? A/2 : A)*S*span;
#ifdef _OPENMP
        #pragma omp parallel for
#endif
        for(int pair=0;pair<count;++pair) {
            int a=pair/S/span, d=pair%S, low=pair/S%span;
            int u=d+1-q;
            vector<T> tmp(U),aux(U),sum(4*U);
            for(int b:{0,1}) {
                int next=a/2+b*H;
                Long den=W[old(a+b*A)];
                for(int k:{0,1}) for(int delta=0;delta<min(H,2);++delta) {
                    int child=(2*low+delta)%H;
                    T* part=sum.data()+(2*k+delta)*U;
                    int last=-1;
                    for(int i:{0,1}) {
                        int j=(u+i+k+2*q)%2;
                        int e=(u-q*i+q*j+p*k)/2+(n/2)*(a%2)+q-1;
                        if(e<0 || e>=S) throw logic_error("carry");
                        if(e!=last) {
                            axis(f+size_t((next*S+e)*H+child)*U,tmp.data(),1,k);
                            last=e;
                        }
                        axis(tmp.data(),aux.data(),M,j);
                        axis(aux.data(),part,M*M,i,i==1);
                    }
                }
                // For g=0 use delta=0 at k=0 and delta=1 at k=1.
                // For g=1 reverse both. H=1 forgets delta in the child.
                auto x=sum.data(),y=x+(H>1 ? U : 0);
                for(int h=low;h<H;h+=span) {
                    auto out=g+size_t((a*S+d)*H+h)*U;
                    Long l=W[2*h],r=W[2*h+1];
                    for(int t=0;t<U;++t) {
                        T z;
                        if constexpr(pilot) {
                            float L=float(double(l)/den),R=float(double(r)/den);
                            z=max(L*x[t]+R*y[t+2*U],R*y[t]+L*x[t+2*U]);
                        } else {
                            Long num=max(l*x[t]+r*y[t+2*U],r*y[t]+l*x[t+2*U]);
                            z=Word((num+den-1)/den);
                        }
                        out[t]=b ? max(out[t],z) : z;
                    }
                }
            }
        }
        if constexpr(pilot) {
            // Complement guesses save half the float work. The integer test
            // above always visits every state, independently of this guess.
#ifdef _OPENMP
            #pragma omp parallel for
#endif
            for(int d=0;d<states/2;++d) {
                int e=(A*S-1-d/H)*H+d%H;
                for(int i=0;i<M;++i) for(int j=0;j<M;++j) {
                    auto src=g+size_t(d)*U+(i*M+j)*M;
                    auto dst=g+size_t(e)*U+(((M-i)%M)*M+(M-j)%M)*M;
                    dst[0]=src[0];
                    for(int k=1;k<M;++k) dst[M-k]=src[k];
                }
            }
        }
    }
};

// At 1 retain e=y_0 xor w_1 and l=t_(c-1) xor w_1.
// Complement symmetry leaves e,h fixed, flips l, and reflects each ray.
// Store only a<16. A child with a'>=16 uses reflected column indices.
struct Linked: Delayed {
    Mesh reflected;
    explicit Linked(int m): Delayed(1,1,7,{
        10000000,9659376,9837475,9818959,9895906,9760983,
        9891176,9765650,9949995,9707920,9887053,9769723,
        9934684,9722882,9889307,9767496,9968310,9690084,
        9848558,9807909,9925300,9732075,9887715,9769068,
        9958636,9699498,9856923,9799586,9928884,9728562,
        9883059,9773671},m), reflected(m,true) {
        states*=2; // Four (e,l) pairs, half of the low windows.
        for (auto maps:{&reflected.linear,&reflected.square})
            for (auto& map:*maps) for (auto& edge:map) {
                edge.l=(M-edge.l)%M;
                edge.r=(M-edge.r)%M;
            }
    }
    size_t offset(int a,int u,int h,int slot) const {
        if (a<0 || a>=16 || u<0 || u>=6 || h<0 || h>=16 || slot<0 || slot>=4)
            throw logic_error("linked state");
        return size_t(((a*6+u)*16+h)*4+slot)*U;
    }
    template<class T>
    void apply(const T* f,T* g) const {
#ifdef _OPENMP
        #pragma omp parallel for
#endif
        for(int index=0;index<states/2;++index) {
            int slot=index%4, e=slot/2, guess=e^(slot%2);
            int low=(index/4)%8, u=(index/32)%6, a=index/192;
            vector<T> tmp(U),aux(U),sum(4*U);
            for(int b:{0,1}) {
                const Mesh& mesh=b ? reflected : static_cast<const Mesh&>(*this);
                int next=a/2+16*b;
                Long den=W[old(a+32*b)];
                for(int k:{0,1}) for(int z:{0,1}) {
                    int child=2*low+(guess^k);
                    int pair=2*(z^(e&k))+(e^k);
                    T* part=sum.data()+(2*z+k)*U;
                    int last=-1;
                    for(int i:{0,1}) {
                        int j=(u+i+k)%2;
                        int v=(u-i+j+k)/2+2*(a%2);
                        if(v!=last) {
                            size_t pos=b ? offset(31-next,5-v,child,pair^1)
                                         : offset(next,v,child,pair);
                            mesh.axis(f+pos,tmp.data(),1,k);
                            last=v;
                        }
                        mesh.axis(tmp.data(),aux.data(),M,j);
                        mesh.axis(aux.data(),part,M*M,i,i==1);
                    }
                }
                for(int h=low;h<16;h+=8) {
                    auto out=g+offset(a,u,h,slot);
                    Long l=W[2*h+guess],r=W[2*h+(guess^1)];
                    for(int t=0;t<U;++t) {
                        T value;
                        if constexpr(is_same_v<T,float>) {
                            float L=float(double(l)/den),R=float(double(r)/den);
                            value=max(L*sum[t]+R*sum[t+U],L*sum[t+2*U]+R*sum[t+3*U]);
                        } else {
                            Long num=max(l*sum[t]+r*sum[t+U],l*sum[t+2*U]+r*sum[t+3*U]);
                            value=Word((num+den-1)/den);
                        }
                        out[t]=b ? max(out[t],value) : value;
                    }
                }
            }
        }
    }
};

// The linked transfer at 1 with D=8, L=6. Store only x<=y in the
// coordinates (x,Jy,z) of seventh_slope.md and only a<32 by reflection.
struct Folded: Delayed {
#ifdef SELECTOR_SMALL_TEST
    static constexpr int m=8;
#else
    static constexpr int m=64;
#endif
    static constexpr int pairs=m*(m+1)/2;
    static constexpr size_t slab=6*32*4*pairs*m;
    template<class T> using Table=array<vector<T>,32>;
    Mesh reflected;
    Folded(): Delayed(1,1,8,{
        10000000,9655760,9832425,9820324,9886265,9766843,9890259,9762899,
        9944822,9709334,9892937,9760256,9935811,9718140,9893639,9759564,
        9957998,9696486,9844768,9808011,9923404,9730290,9888724,9764414,
        9957030,9697430,9847294,9805495,9926918,9726845,9884630,9768459,
        9982476,9672710,9843474,9809301,9901257,9752055,9892078,9761104,
        9958614,9695887,9873239,9779728,9929965,9723860,9881687,9771367,
        9969083,9685705,9845008,9807773,9911718,9741762,9891203,9761967,
        9960084,9694456,9860610,9792254,9927485,9726290,9877378,9775630},m), reflected(m) {
        for (auto maps:{&reflected.linear,&reflected.square})
            for (auto& map:*maps) for (auto& edge:map) {
                edge.l=(m-edge.l)%m;
                edge.r=(m-edge.r)%m;
            }
    }
    static int row(int x,int y) {
        if (x>y) swap(x,y);
        return (y*(y+1)/2+x)*m;
    }
    static size_t offset(int u,int h,int slot) {
        if (u<0 || u>=6 || h<0 || h>=32 || slot<0 || slot>=4)
            throw logic_error("folded state");
        return size_t((u*32+h)*4+slot)*pairs*m;
    }
    template<class T>
    static T blend(Edge map,T left,T right) {
        if constexpr(is_same_v<T,float>)
            return float(double(map.u)/Q)*left+float(double(map.v)/Q)*right;
        else
            return Word((map.u*left+map.v*right+Q-1)/Q);
    }

    // For fixed k and prediction z, sum the two linear interpolants
    // over i before applying the common quadratic stencil.
    template<class T>
    static void project(const T* const* src,T* out,const Mesh& mesh,
                        int x,int y,int parity,int k) {
        T tmp[m];
        for(int i:{0,1}) {
            int j=parity^i;
            Edge X=mesh.linear[i][x],Y=mesh.linear[1-j][y];
            auto ll=src[i]+row(X.l,Y.l), lr=src[i]+row(X.l,Y.r);
            auto rl=src[i]+row(X.r,Y.l), rr=src[i]+row(X.r,Y.r);
            for(int t=0;t<m;++t) {
                T val=blend(X,blend(Y,ll[t],lr[t]),blend(Y,rl[t],rr[t]));
                tmp[t]=i ? tmp[t]+val : val;
            }
        }
        const auto& map=mesh.square[k];
        for(int t=0;t<m;++t)
            out[t]=blend(map[t],tmp[map[t].l],tmp[map[t].r]);
    }

    template<class T>
    void apply(const Table<T>& f,int a,vector<T>& g) const {
#ifdef _OPENMP
        #pragma omp parallel for
#endif
        for(int index=0;index<6*16*4;++index) {
            int slot=index%4, e=slot/2, guess=e^(slot%2);
            int low=(index/4)%16,u=index/64;
            for(int b:{0,1}) {
                const Mesh& mesh=b ? reflected : static_cast<const Mesh&>(*this);
                Long den=W[old(a+64*b)];
                const T* src[2][2][2];
                for(int z:{0,1}) for(int k:{0,1}) for(int i:{0,1}) {
                    int j=(u+i+k)%2, v=(u-i+j+k)/2+2*(a%2);
                    int h=2*low+(guess^k), pair=2*(z^(e&k))+(e^k);
                    src[z][k][i]=b ? f[31-a/2].data()+offset(5-v,h,pair^1)
                                   : f[a/2].data()+offset(v,h,pair);
                }
                for(int y=0;y<m;++y) for(int x=0;x<=y;++x) {
                    T sum[2][2][m];
                    for(int z:{0,1}) for(int k:{0,1})
                        project(src[z][k],sum[z][k],mesh,x,y,(u+k)%2,k);
                    for(int h=low;h<32;h+=16) {
                        auto out=g.data()+offset(u,h,slot)+row(x,y);
                        Long l=W[2*h+guess],r=W[2*h+(guess^1)];
                        for(int t=0;t<m;++t) {
                            T value;
                            if constexpr(is_same_v<T,float>) {
                                float L=float(double(l)/den),R=float(double(r)/den);
                                value=max(L*sum[0][0][t]+R*sum[0][1][t],
                                          L*sum[1][0][t]+R*sum[1][1][t]);
                            } else {
                                Long num=max(l*sum[0][0][t]+r*sum[0][1][t],
                                             l*sum[1][0][t]+r*sum[1][1][t]);
                                value=Word((num+den-1)/den);
                            }
                            out[t]=b ? max(out[t],value) : value;
                        }
                    }
                }
            }
        }
    }

    void check(int steps,Long cap) const {
        Table<float> trial;
        for(auto& v:trial) v.assign(slab,1);
        {
            vector<float> even(slab),odd(slab);
            for(int step=1;step<=steps;++step) {
                Table<float> next;
                constexpr size_t stride=4051;
                vector<float> sample;
                if(step%4==0)
                    for(const auto& v:trial)
                        for(size_t j=0;j<slab;j+=stride) sample.push_back(v[j]);
                // Only these two outputs read slabs d and 31-d.
                for(int d=0;d<16;++d) {
                    apply(trial,2*d,even);
                    apply(trial,2*d+1,odd);
                    for(auto& v:even) v*=0.04f;
                    for(auto& v:odd) v*=0.04f;
                    next[2*d].swap(even);
                    next[2*d+1].swap(odd);
                    even.swap(trial[d]);
                    odd.swap(trial[31-d]);
                }
                trial.swap(next);
                if(!sample.empty()) {
                    double peak=0;
                    size_t pos=0;
                    for(const auto& v:trial)
                        for(size_t j=0;j<slab;j+=stride)
                            peak=max(peak,25.0*v[j]/sample[pos++]);
                    cout<<" trial "<<step<<" sampled ratio "<<peak<<endl;
                    if(peak<24.846) break;
                }
            }
        }
        float top=0;
        for(const auto& v:trial) top=max(top,*max_element(v.begin(),v.end()));
        Table<Word> f;
        for(int a=0;a<32;++a) {
            f[a].resize(slab);
            for(size_t j=0;j<slab;++j) {
                double y=double(trial[a][j])*scale/top;
                if (!(1<=y && y<=scale)) throw logic_error("candidate");
                f[a][j]=Word(y);
            }
            vector<float>().swap(trial[a]);
        }
        vector<Word> g(slab);
        Long upper=0;
        for(int a=0;a<32;++a) {
            apply(f,a,g);
            for(size_t j=0;j<slab;++j) {
                Word v=f[a][j];
                if(!v || v>scale) throw logic_error("candidate size");
                upper=max(upper,Long(1000000)*g[j]/v+1);
            }
        }
        cout<<" nodes "<<32*slab<<" bound "<<upper<<"/1000000"<<endl;
        if(upper>cap) throw logic_error("folded upper bound failed");
    }
};

void one() {
    cout<<"delay 1"<<flush;
    check(Delayed(1,1,7,{
        10000000,9666312,9840315,9823174,9896613,9767293,
        9894486,9769394,9950401,9714495,9890039,9773786,
        9936460,9728125,9894798,9769085,9967870,9697471,
        9847906,9815601,9927549,9736857,9886807,9776981,
        9960528,9704618,9857335,9806212,9932315,9732185,
        9883590,9780163}),54);
}

void other() {
    cout<<"delay 3"<<flush;
    check(Delayed(3,1,7,{10000000,9806000,9936000,9869000}),36);
    cout<<"delay 5"<<flush;
    check(Delayed(5,1,5,{10000000,9880000}),32);
    cout<<"delay 1/3"<<flush;
    check(Delayed(1,3,7,{10000000,9900000}),40);
}

void ordinary() {
    auto test=[](int m,int r,int rays,int steps){
        cout<<r<<" mod "<<m<<flush;
        check(Ordinary(rays,m,r),steps);
    };
    for(int r:{7,9,13,19,23,25,27,29}) test(64,r,36,32);
    for(int r:{31,33,47,49,61}) test(128,r,36,32);
    for(int r:{43,125}) test(256,r,36,36);
    for(int r:{15,17,63}) test(128,r,48,38);
    test(256,127,48,40);
    test(128,21,72,40);
}

// The linked comparison at 1 has a larger memory requirement.
void linked(Long cap) {
    cout<<"linked 1"<<flush;
    check(Linked(64),48,cap);
}

void remaining(int rank,Long cap) {
    bool sixth=rank>=6, seventh=rank>=7;
    auto test=[cap](int m,int r,int rays,int steps){
        cout<<r<<" mod "<<m<<flush;
        check(Ordinary(rays,m,r),steps,cap);
    };
    for(int r:{13,19,25,27}) test(64,r,36,32);
    test(64,23,sixth?48:36,sixth?38:32);
    for(int r:{7,9}) test(64,r,sixth?64:48,38);
    test(64,29,seventh?64:48,38);
    for(int r:{31,47}) test(128,r,seventh?48:36,seventh?40:32);
    for(int r:{49,61}) test(128,r,36,32);
    test(128,33,48,38);
    test(128,59,48,36);
    test(256,125,36,36);
    test(256,43,sixth?64:48,38);
    for(int r:{63,65,111,113}) test(256,r,48,38);
    test(256,127,seventh?64:48,40);
    test(512,85,48,36);
    if (seventh) test(512,255,64,40);

    cout<<"delay 3"<<flush;
    if (seventh) {
        check(Delayed(3,1,7,{10000000,9801987,9910404,9890603,
                              9950125,9851119,9940180,9860975},64),38,cap);
    } else {
        check(Delayed(3,1,7,{10000000,9806000,9936000,9869000},72),40,cap);
    }
    cout<<"delay 21"<<flush;
    check(Delayed(21,1,6,{10000000,9900000}),32,cap);
    for(int p:{15,17}) {
        cout<<"delay "<<p<<flush;
        check(Delayed(p,1,7,{10000000,9900000}),38,cap);
    }
    cout<<"delay 5"<<flush;
    check(Delayed(5,1,6,{10000000,9880000},sixth?64:48),36,cap);
    cout<<"delay 1/3"<<flush;
    check(Delayed(1,3,8,{10000000,9897000},sixth?64:48),46,cap);
}

void eighth_base() {
    constexpr Long cap=24836538;
    auto test=[](int m,int r,int rays,int steps) {
        cout<<r<<" mod "<<m<<flush;
        check(Ordinary(rays,m,r),steps,cap);
    };
    for(int r:{25,27}) test(64,r,36,32);
    for(int r:{13,19}) test(64,r,48,40);
    test(64,23,64,40);
    for(int r:{49,61}) test(128,r,36,32);
    test(128,59,48,36);
    for(int r:{29,35,47,55,57}) test(128,r,48,40);
    for(int r:{31,33}) test(128,r,64,40);
    test(128,9,96,40);
    test(256,125,36,36);
    for(int r:{111,113}) test(256,r,48,38);
    for(int r:{63,65}) test(256,r,64,40);
    test(256,127,96,40);
    test(512,85,64,40);
    test(512,255,96,40);

    cout<<"delay 5"<<flush;
    check(Delayed(5,1,6,{10000000,9859449,9947682,9911304},48),40,cap);
    cout<<"delay 1/3"<<flush;
    check(Delayed(1,3,8,{10000000,9897916,9956819,9940841},64),46,cap);
    cout<<"delay 7"<<flush;
    check(Delayed(7,1,6,{10000000,9900000},64),40,cap);
    cout<<"delay 11"<<flush;
    check(Delayed(11,1,5,{10000000,9900000},64),40,cap);
    cout<<"delay 21"<<flush;
    check(Delayed(21,1,6,{10000000,9900000}),32,cap);
    for(int p:{15,17,43}) {
        cout<<"delay "<<p<<flush;
        check(Delayed(p,1,7,{10000000,9900000}),p==43 ? 40 : 38,cap);
    }
}

void eighth_three() {
    cout<<"delay 3"<<flush;
    check(Delayed(3,1,7,{
        10000000,9779693,9896844,9881628,9940830,9837904,9935473,9843208,
        9974495,9804700,9920097,9858465,9955657,9823253,9924572,9854020},64),42,24836538);
}

#if !defined(SELECTOR_SMALL_TEST) && !defined(SELECTOR_QUADRATIC)
int main(int argc,char** argv) {
    string mode=argc==1 ? "all" : argv[1];
    if (argc==2) {
        if (mode=="--eighth-lifts") {
            check(Ordinary(64,1024,511),44,24836538);
            check(Ordinary(64,2048,1023),46,24836538);
            return 0;
        }
        if (mode=="--eighth-base") {
            eighth_base();
            return 0;
        }
        if (mode=="--eighth-three") {
            eighth_three();
            return 0;
        }
        if (mode=="--seventh-linked") {
            Folded().check(72,24847000);
            return 0;
        }
        if (mode=="--seventh-base") {
            // Excludes the linked family near ±1 in seventh_slope.md.
            remaining(7,24847000);
            return 0;
        }
        for (bool sixth:{false,true}) {
            string prefix=sixth ? "--sixth" : "--fifth";
            Long cap=sixth ? 24852000 : 24853500;
            if (mode==prefix || mode==prefix+"-base" ||
                mode==(sixth ? "--sixth-linked" : "--linked")) {
                if (mode==prefix || mode==prefix+"-base") remaining(sixth?6:5,cap);
                if (mode!=prefix+"-base") linked(cap);
                return 0;
            }
        }
    }
    if (argc>2 || (mode!="all" && mode!="one" && mode!="other" && mode!="ordinary"))
        throw logic_error("use one, other, ordinary, all, --fifth, --sixth, --seventh-linked --seventh-base, --eighth-base, --eighth-lifts or --eighth-three");
    if (mode=="all" || mode=="one") one();
    if (mode=="all" || mode=="other") other();
    if (mode=="all" || mode=="ordinary") ordinary();
}
#endif
