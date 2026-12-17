// Shared local checks and fixed-point contractions for the trace tests.
// All fixed-point arrays use unit 1/S.
#pragma once
#include <algorithm>
#include <array>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <vector>
#include <gmpxx.h>
using namespace std;
using Big = mpz_class;
using I = int64_t;
using W = __int128;
Big wide(W x){ return (Big(I(x/(W(1)<<60)))<<60)+I(x%(W(1)<<60)); }
using Vec = vector<I>;
constexpr I S = I(1)<<51, billion = 1000000000;
#if defined(ISOLATION_RAYS)
static_assert(ISOLATION_RAYS==352 || ISOLATION_RAYS==384);
constexpr int n=ISOLATION_RAYS;
constexpr I alpha=n==352 ? 1016513889 : 1016514082;
constexpr I linear=n==352 ? 3103989364184835 : 3103988163184336;
#elif defined(PARALLEL_TRACE)
constexpr int n=128;
constexpr I alpha=1011948634, linear=3104076257572220;
#elif defined(RETUNED_208)
#if !defined(ENDPOINT_208) || !defined(TWO_QUADRATICS)
#error "Retuned certificate requires ENDPOINT_208 with two or three quadratic slots"
#endif
constexpr int n=208;
constexpr I alpha=1016511693, linear=3104004580798059;
#elif defined(ENDPOINT_208)
constexpr int n=208;
constexpr I alpha=1016510127, linear=3104058614219190;
#elif defined(FINE_TRACE)
constexpr int n=128;
constexpr I alpha=1016505976, linear=3104076257572220;
#else
constexpr int n=64;
constexpr I alpha=1016481678, linear=3104218227018166;
#endif
#ifdef TWISTED_TRACE
constexpr int first=0;
#else
constexpr int first=-1;
#endif
constexpr int r=32, d=3*r, k=(3-first)*r, D=(2-first)*n*(n+1)/2;
constexpr I unit = 1000000000000000;
constexpr I quadratic = 5123105626;
constexpr W sq(W x){ return x*x; }
void require(bool b, int line){
    if(!b){ cerr<<"failed line "<<line<<"\n"; abort(); }
}
#define CHECK(expr) require((expr),__LINE__)
Vec load(ifstream& f,int m,I cap=64){
    Vec v(m);
    CHECK(f.read(reinterpret_cast<char*>(v.data()),8*m).good());
    for(I x:v) CHECK(-cap*S<x && x<cap*S);
    return v;
}
bool small(const I* a,int len,W limit){
    for(int i=0;i<len;i++){
        limit-=sq(a[i]);
        if(limit<0)return false;
    }
    return true;
}
struct Point{I x,y;};
I det(Point a,Point b){return a.x*b.y-a.y*b.x;}
struct Arc{int to; Big num,den;};
vector<Arc> arcs[2][n];
void mesh(const Vec& ticks,const Vec& h){
    Point p[n+1];
    CHECK(ticks.front()==0 && ticks.back()<1440);
    for(int j:{360,1080})CHECK(find(ticks.begin(),ticks.end(),j)!=ticks.end());
    for(int i=0;i<n;i++){
        I a=ticks[i];
        CHECK(h[i]>0 && (!i || ticks[i-1]<a));
        p[i]=a<720 ? Point{360,a-360} : Point{1080-a,360};
    }
    W basis=0;
    for(int i=0;i<n;i++){
        CHECK(h[i]<=2*S);
        if(ticks[i]==360 || ticks[i]==1080)basis+=h[i];
        CHECK(sq(W(11)*90*h[i])>=25*sq(S/4)*(sq(p[i].x)+sq(p[i].y)));
    }
    CHECK(100*basis<117*W(S));
    p[n]={-360,360};
    for(int i=0;i<n;i++)for(int bit:{0,1}){
        auto [x,y]=p[i];
        Point q=bit ? Point{y-2*x,y} : Point{x,x-2*y};
        if(q.x+q.y<0 || (q.x+q.y==0 && q.x<0))q={-q.x,-q.y};
        for(int j=0;j<n;j++){
            I a=det(q,p[j+1]), b=det(p[j],q), c=det(p[j],p[j+1]);
            if(a<0 || b<0)continue;
            CHECK(c>0);
            for(int u:{0,1})if(I w=u?b:a){
                int l=(j+u)%n;
                arcs[bit][i].push_back({l,Big(w)*unit*h[l],Big(c)*linear*h[i]});
            }
            break;
        }
        CHECK(!arcs[bit][i].empty());
    }
}
int row(int s,int i,int j){
    if(i<j)swap(i,j);
    return (s-first)*n*(n+1)/2+i*(i+1)/2+j;
}
// Each exact M weight differs from its downward truncation by <1/S.
void fits(const Vec& F,const Vec& Z,const Vec& R,const Vec& Zh,const Vec& L){
    for(int s=first;s<=1;s++)for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
        int a=row(s,i,j);
        I h=F[a*r];
        CHECK(h>S*97/100 && h<S*102/100);
        CHECK(small(&Z[a*k],k,sq(S+S/100000)));
        CHECK(small(&Zh[a*(r-1)],r-1,sq(S+S/100000)));
        constexpr int tail=k/r;
        for(int block=0;block<=tail;block++){
            // 0 = parent, then images for digits first through 1, then parent tail.
            array<W,r> sum{};
            if(block==0 || block==tail){
                for(int t=0;t<r;t++)sum[t]=W(S)*F[a*r+t];
            }else for(int u:{0,1}){
                int b=s+block+first-u, v=(b+4)%2, c=(b-v)/2;
                CHECK(first<=c && c<=1);
                for(auto& l:arcs[u][i])for(auto& m:arcs[v][j]){
                    Big z=(Big(2)*S*l.num*m.num)/(l.den*m.den);
                    CHECK(z>=0 && z<4*S);
                    int dest=row(c,l.to,m.to);
                    for(int t=0;t<r;t++)sum[t]+=W(z.get_si())*F[dest*r+t];
                }
            }
            W budget=sq(24*S);
#if defined(TWO_QUADRATICS) && !defined(RETUNED_208)
            if(block!=tail)budget=sq((block==0?185:119)*S/10);
#endif
            for(int t=0;t<r;t++){
                W val=sum[t]/h;
                CHECK(-25*S<val && val<25*S);
                budget-=sq(val);
                CHECK(budget>=0);
                if(block==tail && t==0)continue;
                W fit=0;
                if(block==tail){
                    for(int l=0;l<r-1;l++)fit+=W(Zh[a*(r-1)+l])*L[l*(r-1)+t-1];
                }else{
                    for(int l=0;l<k;l++)fit+=W(Z[a*k+l])*R[l*k+block*r+t];
                }
                W delta=val-fit/S;
                CHECK(-1024<delta && delta<1024);
            }
        }
    }
    cout<<D<<" local rows verified"<<endl;
}

// One mode. Contract 32 coefficients, then apply the 3 by 3 congruence.
// Output axes rotate to place the next unprocessed axis first.
Vec mode(const Vec& A, const Vec& B, int bit){
    int m=B.size()/r;
    int rest=A.size()/d;
    Vec out(static_cast<size_t>(rest)*m*3);
    constexpr int T[3][3]={{3072,6144,3072},{2720,0,-2720},{1200,-2400,1200}};
    constexpr int V[3][3][3]={{{1,2,1},{0,-2,-2},{0,0,4}},
                              {{4,0,0},{-2,-2,0},{1,2,1}},
                              {{1,0,0},{0,1,0},{0,0,1}}};
    I P[3][3]={};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<3;l++)
        P[i][j]+=T[i][l]*V[bit][l][j];
    W denom=W(3468)*(bit==2 ? billion : quadratic);
    // Rest is a multiple of 16 for every contraction.
    CHECK(rest%16==0);
    #pragma omp parallel for schedule(static)
    for(int x=0;x<rest;x+=16)for(int u=0;u<m;u++){
        W rows[3][16]={};
        for(int v=0;v<r;v++)for(int j=0;j<3;j++){
            I b=B[u*r+v];
            const I* a=&A[(3*v+j)*rest+x];
            for(int l=0;l<16;l++)rows[j][l]+=W(b)*a[l];
        }
        for(auto& row:rows)for(W& a:row)a/=S;
        for(int i=0;i<3;i++)for(int l=0;l<16;l++){
            W y=0;
            for(int j=0;j<3;j++)y+=P[i][j]*rows[j][l];
            y=y*billion/denom;
            CHECK(-64*S<y && y<64*S);
            out[((x+l)*m+u)*3+i]=I(y);
        }
    }
    return out;
}
