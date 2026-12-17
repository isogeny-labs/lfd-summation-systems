// Verify the candidate from fit_third_trace.py. See third_trace.md.
#ifdef ISOLATION_RAYS
#define THREE_QUADRATICS
#define RETUNED_208
#endif
#ifdef THREE_QUADRATICS
#define TWO_QUADRATICS
#define ENDPOINT_208
#include <cstdio>
#endif
#include "trace_modes.hpp"
#ifdef THREE_QUADRATICS
#include "affine_cells.hpp"
#endif

Vec tensor(const Vec& G, const Vec* B, int word){
    Vec A=G;
    for(int i=0;i<3;i++){
        int bit=word<0 ? 2 : (word>>i)&1;
        int prev=word<0 ? 0 : (word>>((i+2)%3))&1;
        A=mode(A,B[word<0 ? 0 : 2+bit-prev],bit);
    }
    return A;
}
#ifdef ENDPOINT_208
#ifdef THREE_QUADRATICS
// Upper bounds for the two contractions and lower bound for the
// normalized parent contribution, all in ten-thousandths.
int pair_cost[D], triple_cost[D], parent_floor[D];
#endif
// Keep the first fitted tail row instead of spending the full Frobenius
// budget. The first quadratic coordinate is still summed out in the Gram.
void tail_bound(const Vec& A,const Vec& Zh,int begin,int end,int numerator) {
    constexpr int count=r-1;
    constexpr I scale=1024;
    W gram[count][count]={};
    for(int i=0;i<count;i++)for(int j=0;j<=i;j++){
        W sum=0;
        for(int b=0;b<3;b++)for(int y=3;y<d;y++)for(int z=begin;z<end;z++){
            int offset=(b*d+y)*d+z;
            sum+=W(A[3*(i+1)*d*d+offset])*A[3*(j+1)*d*d+offset];
        }
        gram[i][j]=gram[j][i]=sum;
    }
    W cap=sq(W(scale)*S*numerator/10000);
    for(int a=0;a<D;a++){
        I v[count];
        for(int i=0;i<count;i++){
            v[i]=Zh[a*count+i]/(S/scale);
            CHECK(-scale<=v[i] && v[i]<=scale);
        }
        W total=0;
        for(int i=0;i<count;i++)for(int j=0;j<count;j++)
            total+=gram[i][j]*v[i]*v[j];
        CHECK(0<=total && total<=cap);
#ifdef THREE_QUADRATICS
        int lo=0,hi=numerator;
        while(hi-lo>1){
            int mid=(lo+hi)/2;
            if(total<=sq(W(scale)*S*mid/10000))hi=mid;
            else lo=mid;
        }
        (begin==0?pair_cost:triple_cost)[a]=hi;
#endif
    }
}
#endif
#ifdef TWO_QUADRATICS
// Match a residual cap (in 10^-7) to a certified lower pivot
// threshold (in 10^-3) at the same local row.
#ifdef RETUNED_208
constexpr int floors[]={700,733,765,779};
constexpr int caps[]={311,311,311,311};
#else
constexpr int floors[]={727,733,765,779};
constexpr int caps[]={255,263,265,283};
#endif
int tier[D]={};
#endif
void positive(const Vec& G,const Vec& Zh,const Vec& L){
    Vec B(static_cast<size_t>(r)*r);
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
#ifdef ENDPOINT_208
    tail_bound(A,Zh,0,3,456);
    tail_bound(A,Zh,3,d,208);
    #ifdef RETUNED_208
    constexpr int lower=700;
    #else
    constexpr int lower=727;
    #endif
#else
    constexpr int lower=700;
#endif
    // Only use the canonical order for each cyclic orbit of leading slots.
    // Central term plus three times the first-slot deviation, at every row.
    #pragma omp parallel for
    for(int a=0;a<D;a++){
        W K[3][3][3];
        for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<3;l++){
            W y=W(A[(i*d+j)*d+l])*S;
            for(int t=1;t<r;t++)y+=W(3)*Zh[a*(r-1)+t-1]*A[((3*t+i)*d+j)*d+l];
            K[i][j][l]=y;
        }
        auto passes=[&](int sign,int threshold){
            Big M[8][8];
            for(int i=0;i<8;i++)for(int j=0;j<8;j++){
                int x=(i&1)+(j&1), y=((i>>1)&1)+((j>>1)&1), z=(i>>2)+(j>>2);
                Big u=wide(K[x][y][z])*(x==1?12:17)*(y==1?12:17)*(z==1?12:17);
                M[i][j]=sign*1000*u;
                if(i==j)M[i][j]-=Big(sign==1?threshold:-1300)*17*17*17*S*S;
            }
            // Fraction-free positive pivots (Bareiss).
            Big prev=1;
            for(int i=0;i<8;i++){
                if(M[i][i]<=0)return false;
                for(int j=i+1;j<8;j++)for(int l=i+1;l<8;l++)
                    M[j][l]=(M[i][i]*M[j][l]-M[j][i]*M[i][l])/prev;
                prev=M[i][i];
            }
            return true;
        };
        CHECK(passes(1,lower) && passes(-1,lower));
#ifdef TWO_QUADRATICS
        for(int j=3;j>0;--j)if(passes(1,floors[j])){
            tier[a]=j;
            break;
        }
#ifdef THREE_QUADRATICS
        int lo=floors[tier[a]],hi=1300;
        while(hi-lo>1){
            int mid=(hi+lo)/2;
            if(passes(1,mid))lo=mid;
            else hi=mid;
        }
        parent_floor[a]=10*lo-3*pair_cost[a]-triple_cost[a]-14;
#ifdef RETUNED_208
        CHECK(parent_floor[a]>=5410);
#else
        CHECK(parent_floor[a]>=5680);
#endif
        if(cells::path)cells::capture(a,K,10*lo-parent_floor[a]);
#endif
#endif
    }
#ifdef TWO_QUADRATICS
    for(int j=0;j<4;++j)
        cout<<"floor "<<floors[j]<<" rows "<<count(tier,tier+D,j)<<endl;
#endif
    cout<<"parent tests passed"<<endl;
}
#ifdef TWO_QUADRATICS
#ifndef ENDPOINT_208
#error "TWO_QUADRATICS requires ENDPOINT_208"
#endif
// Keep both quadratic indices in the Gram test. The other three
// indices are the second basis row and the entire last slot.
void two_quadratics(const Vec& E,const Vec& Z){
    constexpr int m=3*k, stride=k*m, scale=1<<21;
    Vec rows(E.size());
    for(int i=0;i<m;i++)for(int j=0;j<m;j++)
        copy_n(E.data()+(i*m+j)*m,m,rows.data()+(3*i+j%3)*stride+(j/3)*m);
    // For each pair of basis indices retain the lower triangle of
    // the nine-by-nine matrix. The opposite triangle follows after
    // contracting both basis indices against the same row.
    using Triangle=array<W,45>;
    vector<Triangle> gram(static_cast<size_t>(k)*k);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<k;++i)for(int j=0;j<k;++j){
        int t=0;
        for(int a=0;a<9;++a)for(int b=0;b<=a;++b){
            const I *u=rows.data()+(9*i+a)*stride,*v=rows.data()+(9*j+b)*stride;
            W sum=0;
            for(int l=0;l<stride;++l)sum+=W(u[l])*v[l];
            gram[i*k+j][t++]=sum;
        }
    }
    cout<<"two quadratic Gram built"<<endl;
    #pragma omp parallel for
    for(int r0=0;r0<D;++r0){
        I row[k];
        for(int i=0;i<k;++i){
            row[i]=Z[r0*k+i]/(S/scale);
            CHECK(-scale-21<=row[i] && row[i]<=scale+21);
        }
        Triangle q{};
        for(int i=0;i<k;++i)for(int j=0;j<k;++j){
            I w=row[i]*row[j];
            for(int t=0;t<45;++t)q[t]+=gram[i*k+j][t]*w;
        }
        const int cap=caps[tier[r0]];
        const Big unit2=Big(S)*S*scale*scale;
        auto nullform=[](int i,int j){return i+j==2?(i==j?-289:288):0;};
        Big M[9][9];
        int t=0;
        for(int a=0;a<9;++a)for(int b=0;b<=a;++b){
            constexpr int A[3][3]={{51,31,196},{31,109,12},{196,12,-118}};
            constexpr int B[3][3]={{49,-6,120},{-6,40,-49},{120,-49,-112}};
            int correction=nullform(a/3,b/3)*A[a%3][b%3]
                          +B[a/3][b/3]*nullform(a%3,b%3);
            int coeff=(a==b?288*cap*cap:0)+100*correction;
            M[a][b]=unit2*coeff-wide(q[t++])*288*10000000*10000000;
        }
        Big prev=1;
        for(int i=0;i<9;++i){
            CHECK(M[i][i]>0);
            for(int j=i+1;j<9;++j)for(int l=i+1;l<=j;++l){
                M[j][l]=(M[j][l]*M[i][i]-M[j][i]*M[l][i])/prev;
            }
            prev=M[i][i];
        }
    }
    cout<<D<<" paired parent and residual tests passed"<<endl;
}
#endif
#ifdef THREE_QUADRATICS
#include "quartic_grid.hpp"
const char* dump_path=nullptr;
#endif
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
#if defined(FINE_TRACE) || defined(ENDPOINT_208)
    CHECK(small(E.data(),E.size(),sq(S*300/1000000)));
#ifdef THREE_QUADRATICS
    if(dump_path){
        FILE* f=fopen(dump_path,"wbx");
        CHECK(f!=nullptr);
        CHECK(fwrite(E.data(),sizeof(I),E.size(),f)==E.size());
        CHECK(fclose(f)==0);
    }
    three_quadratics(E,Z);
#elif defined(TWO_QUADRATICS)
    two_quadratics(E,Z);
#else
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
#ifdef ENDPOINT_208
    #pragma omp parallel for
#else
    W peak=0;
    #pragma omp parallel for reduction(max:peak)
#endif
    for(int a=0;a<D;a++){
        I row[k];
        for(int i=0;i<k;i++)row[i]=Z[a*k+i]/(S/scale);
        W q[3][3]={};
        for(int i=0;i<k;i++)for(int j=0;j<k;j++){
            I w=row[i]*row[j];
            for(int b=0;b<3;b++)for(int c=0;c<3;c++)q[b][c]+=Gram[3*i+b][3*j+c]*w;
        }
#ifdef ENDPOINT_208
        // The quadratic test vector (x²,24xy/17,y²) kills the
        // correction identically. Scale the entire test in GMP.
        const Big unit2=Big(S)*S*scale*scale;
        Big M[3][3];
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){
            int correction=(i+j==2 ? (i==j ? -289 : 288) : 0);
            int coeff=(i==j ? 288*43*43 : 0)+300*correction;
            M[i][j]=unit2*coeff-wide(q[i][j])*288*1000000*1000000;
        }
        CHECK(M[0][0]>0);
        for(int i=1;i<3;i++)for(int j=1;j<3;j++)
            M[i][j]=M[0][0]*M[i][j]-M[i][0]*M[0][j];
        CHECK(M[1][1]>0 && M[1][1]*M[2][2]>M[1][2]*M[2][1]);
#else
        W v=0;
        for(int i=0;i<3;i++){
            W u=0;
            for(int j=0;j<3;j++)u+=q[i][j]<0?-q[i][j]:q[i][j];
            v=max(v,u);
        }
        peak=max(peak,v);
#endif
    }
#ifdef ENDPOINT_208
    cout<<"quadratic contraction < 0.000043"<<endl;
#else
    CHECK(peak<=sq(W(S)*scale*48/1000000));
    cout<<"rounded one-row contraction <= 0.000048"<<endl;
#endif
#endif
#else
    CHECK(small(E.data(),E.size(),sq(S*200/1000000)));
    cout<<"rounded residual norm <= 0.000200"<<endl;
#endif
}
int main(int argc,char** argv){
#ifdef THREE_QUADRATICS
#ifdef RETUNED_208
    CHECK(argc==4);
#else
    CHECK(argc>=2 && argc<=4);
#endif
    if(argc>=3)dump_path=argv[2];
    if(argc==4)cells::path=argv[3];
#else
    CHECK(argc==2);
#endif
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
#ifdef THREE_QUADRATICS
    // Pair the lower bound for each row with its own terminal factor.
    Big den=Big(10000)*S*S*S;
    Big terminal=den;
    for(int a=0;a<D;a++){
        Big u=F[a*r];
        Big value=u*u*u*parent_floor[a];
        if(value<terminal)terminal=value;
    }
#ifdef ISOLATION_RAYS
    CHECK(1000000*terminal>=542000*den);
#elif defined(RETUNED_208)
    CHECK(1000000*terminal>=543300*den);
#else
    CHECK(1000000*terminal>=541535*den);
#endif
    cout<<"terminal millionths "<<1000000*terminal/den<<endl;
#endif
    residual(G,R,Z);
}
