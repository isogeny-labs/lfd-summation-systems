// Keep the same three angular inputs in the residual and the parent.
// Only the optional fourth argument of the grid verifier enables this pass.
#include <omp.h>
namespace cells {
constexpr I lambda=1200000;
constexpr int arcs=8;
constexpr int rays[][2]={{1,0},{2,1},{1,1},{1,2},{0,1},{-1,2},{-1,1},{-2,1},{-1,0}};
constexpr int N=4*arcs;
const char* path=nullptr;
struct Parent{I loss,coeff[27];};
Parent parent[D];
using Quartic=array<I,125>;
vector<Quartic> poly;

void capture(int a,const W (&K)[3][3][3],int loss){
    auto& row=parent[a];
    row.loss=loss;
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int l=0;l<3;l++){
        W b=K[i][j][l]/(W(1)<<78);
        CHECK(-(W(1)<<30)<b && b<(W(1)<<30));
        row.coeff[9*i+3*j+l]=I(b);
    }
}

// Expand x^(4-e)y^e on each adjacent pair of rays. The last
// coefficient is the next arc's first, including at the antipode.
I m[N][5],den[N];
void forms(){
    for(int r=0;r<arcs;r++){
        for(int e=0;e<=4;e++){
            I p[5]={1};
            for(int j=0;j<4;j++){
                int b=j>=4-e;
                for(int a=j+1;a>=0;a--)
                    p[a]=rays[r][b]*p[a]+(a?rays[r+1][b]*p[a-1]:0);
            }
            for(int a=0;a<4;a++)m[4*r+a][e]=p[a];
        }
    }
    for(int i=0;i<N;i++){
        den[i]=m[i][0]+2*m[i][2]+m[i][4];
        I l1=0;
        for(I a:m[i])l1+=abs(a);
        CHECK(den[i]>0 && l1<=750 && l1<=2*den[i]);
    }
}
struct Max{I score=-(I(1)<<60),row=-1;};
void test(int id,const Vec& Z,vector<Max>& out){
    const auto& g=parent[id];
    W norm2=0;
    for(int i=0;i<k;i++)norm2+=sq(Z[id*k+i]);
    I u=I((norm2*1000000+sq(S)-1)/sq(S));
    CHECK(0<=u && u<=1000021 && g.loss>=0 && g.loss<=1590);
    I v0[125];
    for(int i=0;i<125;i++)v0[i]=I(W(poly[id][i])*u*u/1000000000000LL);
    // Lift the triquadratic parent with one x^2+y^2 per slot.
    for(int i=0;i<3;i++)for(int j=0;j<3;j++)for(int k=0;k<3;k++){
        I b=g.coeff[9*i+3*j+k];
        CHECK(-(1LL<<30)<b && b<(1LL<<30));
        I z=I(W(b)*lambda*(i==1?24:17)*(j==1?24:17)*(k==1?24:17)/(4913LL<<24));
        for(int x:{0,2})for(int y:{0,2})for(int z0:{0,2})
            v0[25*(i+x)+5*(j+y)+k+z0]-=z;
    }
    for(I v:v0)CHECK(v>=-2147483648LL && v<=2147483647LL);
    for(int i=0;i<N;i++){
        I b[25]={};
        for(int p=0;p<5;p++)for(int t=0;t<25;t++)
            b[t]+=m[i][p]*v0[25*p+t];
        for(int j=0;j<N;j++){
            I c[5]={};
            for(int p=0;p<5;p++)for(int t=0;t<5;t++)c[t]+=m[j][p]*b[5*p+t];
            for(int k=0;k<N;k++){
                I v=0;
                for(int t=0;t<5;t++)v+=m[k][t]*c[t];
                I norm=den[i]*den[j]*den[k];
                I score=(v+(v>0?norm-1:0))/norm+(lambda/10000)*g.loss;
                auto& dst=out[(i*N+j)*N+k];
                if(score>dst.score)dst={score,id};
            }
        }
    }
}
void finish(const Vec& Z){
    forms();
    vector<Max> caps(static_cast<size_t>(N)*N*N);
    #pragma omp parallel
    {
        vector<Max> local(static_cast<size_t>(N)*N*N);
        #pragma omp for
        for(int i=0;i<D;i++)test(i,Z,local);
        #pragma omp critical
        for(int i=0;i<N*N*N;i++)if(local[i].score>caps[i].score ||
            (local[i].score==caps[i].score && local[i].row<caps[i].row))caps[i]=local[i];
    }
    FILE* f=fopen(path,"wx");
    CHECK(f);
    for(auto a:caps){
        CHECK(a.row>=0);
        CHECK(fprintf(f,"%lld %lld\n",(long long)a.score,(long long)a.row)>0);
    }
    CHECK(!fclose(f));
    cout<<D<<" states, "<<N<<" polar forms, "<<I(D)*N*N*N<<" ratios"<<endl;
}
} // namespace cells
