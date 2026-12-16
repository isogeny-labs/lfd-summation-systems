// Exact a posteriori verifier for the candidate from fit_third_trace.py.
// All fixed-point arrays use unit 1/S. See third_trace.md for error margins.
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
#ifdef FINE_TRACE
constexpr int n=128;
constexpr I alpha=1016505976, linear=3104076257572220;
#else
constexpr int n=64;
constexpr I alpha=1016481678, linear=3104218227018166;
#endif
constexpr int r=32, d=3*r, k=4*r, D=3*n*(n+1)/2;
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
    return (1+s)*n*(n+1)/2+i*(i+1)/2+j;
}
// Each exact M weight differs from its downward truncation by <1/S.
void fits(const Vec& F,const Vec& Z,const Vec& R,const Vec& Zh,const Vec& L){
    for(int s=-1;s<=1;s++)for(int i=0;i<n;i++)for(int j=0;j<=i;j++){
        int a=row(s,i,j);
        I h=F[a*r];
        CHECK(h>S*97/100 && h<S*102/100);
        CHECK(small(&Z[a*k],k,sq(S+S/100000)));
        CHECK(small(&Zh[a*(r-1)],r-1,sq(S+S/100000)));
        for(int block=0;block<=4;block++){
            // 0 = parent, 1..3 = images for -1,0,+1, 4 = parent tail.
            array<W,r> sum{};
            if(block==0 || block==4){
                for(int t=0;t<r;t++)sum[t]=W(S)*F[a*r+t];
            }else for(int u:{0,1}){
                int b=s+block-1-u, v=(b+4)%2, c=(b-v)/2;
                CHECK(-1<=c && c<=1);
                for(auto& l:arcs[u][i])for(auto& m:arcs[v][j]){
                    Big z=(Big(2)*S*l.num*m.num)/(l.den*m.den);
                    CHECK(z>=0 && z<4*S);
                    int dest=row(c,l.to,m.to);
                    for(int t=0;t<r;t++)sum[t]+=W(z.get_si())*F[dest*r+t];
                }
            }
            W budget=sq(24*S);
            for(int t=0;t<r;t++){
                W val=sum[t]/h;
                CHECK(-25*S<val && val<25*S);
                budget-=sq(val);
                CHECK(budget>=0);
                if(block==4 && t==0)continue;
                W fit=0;
                if(block==4){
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
    Vec out(rest*m*3);
    constexpr int T[3][3]={{3072,6144,3072},{2720,0,-2720},{1200,-2400,1200}};
    constexpr int V[3][3][3]={{{1,2,1},{0,-2,-2},{0,0,4}},
                              {{4,0,0},{-2,-2,0},{1,2,1}},
                              {{1,0,0},{0,1,0},{0,0,1}}};
    I P[3][3]={};
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<3;l++)
        P[i][j]+=T[i][l]*V[bit][l][j];
    W denom=W(3468)*(bit==2 ? billion : quadratic);
    // Rest is a multiple of 16 for all three modes.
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
Vec tensor(const Vec& G, const Vec* B, int word){
    Vec A=G;
    for(int i=0;i<3;i++){
        int bit=word<0 ? 2 : (word>>i)&1;
        int prev=word<0 ? 0 : (word>>((i+2)%3))&1;
        A=mode(A,B[word<0 ? 0 : 2+bit-prev],bit);
    }
    return A;
}
void positive(const Vec& G,const Vec& Zh,const Vec& L){
    Vec B(r*r);
    B[0]=S;
    for(int i=1;i<r;i++)for(int j=1;j<r;j++)B[i*r+j]=L[(i-1)*(r-1)+j-1];
    CHECK(small(B.data(),B.size(),sq(400*S)));
    Vec A=tensor(G,&B,-1);
    W pair=sq(S*62/1000),triple=sq(S*31/1000);
    for(int i=3;i<d;i++)for(int j=3;j<d;j++)for(int l=0;l<d;l++){
        W& budget=l<3?pair:triple;
        budget-=sq(A[(i*d+j)*d+l]);
        CHECK(budget>=0);
    }
    // Only use the canonical order for each cyclic orbit of leading slots.
    // Central term plus three times the first-slot deviation, at every row.
    for(int a=0;a<D;a++){
        W K[3][3][3];
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<3;l++){
            W y=W(A[(i*d+j)*d+l])*S;
            for(int t=1;t<r;t++)y+=W(3)*Zh[a*(r-1)+t-1]*A[((3*t+i)*d+j)*d+l];
            K[i][j][l]=y;
        }
        for(int sign:{1,-1}){
            Big M[8][8];
            for(int i=0;i<8;i++)for(int j=0;j<8;j++){
                int x=(i&1)+(j&1), y=((i>>1)&1)+((j>>1)&1), z=(i>>2)+(j>>2);
                Big u=wide(K[x][y][z])*(x==1?12:17)*(y==1?12:17)*(z==1?12:17);
                M[i][j]=sign*100*u;
                if(i==j)M[i][j]-=Big(sign==1?70:-130)*17*17*17*S*S;
            }
            // Fraction-free positive pivots (Bareiss).
            Big prev=1;
            for(int i=0;i<8;i++){
                CHECK(M[i][i]>0);
                for(int j=i+1;j<8;j++)for(int l=i+1;l<8;l++)
                    M[j][l]=(M[i][i]*M[j][l]-M[j][i]*M[i][l])/prev;
                prev=M[i][i];
            }
        }
    }
    cout<<"parent tests passed"<<endl;
}
void residual(const Vec& G,const Vec& R,[[maybe_unused]] const Vec& Z){
    Vec B[4];
    for(int b=0;b<4;b++){
        for(int i=0;i<k;i++)for(int j=0;j<r;j++)B[b].push_back(R[i*k+b*r+j]);
        CHECK(small(B[b].data(),B[b].size(),sq(135*S)));
    }
    Vec E=tensor(G,B,-1);
    for(I& x:E)x=-I(W(x)*alpha/billion);
    constexpr int m=3*k;
    for(int w:{0,7,1,6}){
        Vec A=tensor(G,B,w);
        #pragma omp parallel for
        for(int i=0;i<m;i++)for(int j=0;j<m;j++)for(int l=0;l<m;l++){
            int p=(i*m+j)*m+l;
            E[p]+=A[p];
            if(w==1 || w==6)E[p]+=A[(j*m+l)*m+i]+A[(l*m+i)*m+j];
        }
        cout<<"word "<<w<<" checked"<<endl;
    }
#ifdef FINE_TRACE
    CHECK(small(E.data(),E.size(),sq(S*300/1000000)));
    // Flatten on the first mode. Contract its basis index against
    // every actual row. The remaining 3 x 3 Grams act on quadratics.
    W Gram[m][m]={};
    constexpr int step=m*m;
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<m;i++)for(int j=0;j<=i;j++){
        W v=0;
        for(int t=0;t<step;t++)v+=W(E[i*step+t])*E[j*step+t];
        Gram[i][j]=Gram[j][i]=v;
    }
    constexpr I scale=1<<14;
    W peak=0;
    #pragma omp parallel for reduction(max:peak)
    for(int a=0;a<D;a++){
        I row[k];
        for(int i=0;i<k;i++)row[i]=Z[a*k+i]/(S/scale);
        W q[3][3]={};
        for(int i=0;i<k;i++)for(int j=0;j<k;j++){
            I w=row[i]*row[j];
            for(int b=0;b<3;b++)for(int c=0;c<3;c++)q[b][c]+=Gram[3*i+b][3*j+c]*w;
        }
        W v=0;
        for(int i=0;i<3;i++){
            W u=0;
            for(int j=0;j<3;j++)u+=q[i][j]<0?-q[i][j]:q[i][j];
            v=max(v,u);
        }
        peak=max(peak,v);
    }
    CHECK(peak<=sq(W(S)*scale*48/1000000));
    cout<<"rounded one-row contraction <= 0.000048"<<endl;
#else
    CHECK(small(E.data(),E.size(),sq(S*200/1000000)));
    cout<<"rounded residual norm <= 0.000200"<<endl;
#endif
}
int main(int argc,char** argv){
    CHECK(argc==2);
    ifstream f(argv[1],ios::binary);
    Vec ticks=load(f,n), h=load(f,n), F=load(f,D*r), G=load(f,d*d*d);
    Vec Z=load(f,D*k), R=load(f,k*k), Zh=load(f,D*(r-1)), L=load(f,(r-1)*(r-1),256);
    CHECK(f.peek()==EOF);
    for(int i=0;i<d;i++)for(int j=0;j<d;j++)for(int l=0;l<d;l++){
        I &a=G[(i*d+j)*d+l], &b=G[(j*d+l)*d+i], &c=G[(l*d+i)*d+j];
        I t=min({a,b,c});
        a=b=c=t;
    }
    CHECK(small(G.data(),G.size(),sq(4*S)));
    mesh(ticks,h);
    fits(F,Z,R,Zh,L);
    positive(G,Zh,L);
    residual(G,R,Z);
}
