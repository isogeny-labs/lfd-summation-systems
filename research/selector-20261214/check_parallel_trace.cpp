// Two parallel correlations. Vertex labels stay fixed when swapping edges.
#define PARALLEL_TRACE
#include "trace_modes.hpp"

void parent(const Vec& G,const Vec& Zh,const Vec& L){
    Vec B(r*r);
    B[0]=S;
    for(int i=1;i<r;i++)for(int j=1;j<r;j++)B[i*r+j]=L[(i-1)*(r-1)+j-1];
    CHECK(small(B.data(),B.size(),sq(400*S)));
    Vec A=mode(mode(G,B,2),B,2);
    W budget=sq(S*130/1000);
    for(int i=3;i<d;i++)for(int j=3;j<d;j++){
        budget-=sq(A[i*d+j]);
        CHECK(budget>=0);
    }
    for(int a=0;a<D;a++){
        W K[3][3];
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){
            W y=W(A[i*d+j])*S;
            for(int t=1;t<r;t++)y+=W(2)*Zh[a*(r-1)+t-1]*A[(3*t+i)*d+j];
            K[i][j]=y;
        }
        for(int sign:{1,-1}){
            Big M[4][4];
            for(int i=0;i<4;i++)for(int j=0;j<4;j++){
                int x=(i&1)+(j&1), y=(i>>1)+(j>>1);
                M[i][j]=wide(K[x][y])*sign*100*(x==1?12:17)*(y==1?12:17);
                if(i==j)M[i][j]-=Big(sign==1?79:-130)*17*17*S*S;
            }
            Big prev=1;
            for(int i=0;i<4;i++){
                CHECK(M[i][i]>0);
                for(int j=i+1;j<4;j++)for(int l=i+1;l<4;l++)
                    M[j][l]=(M[i][i]*M[j][l]-M[j][i]*M[i][l])/prev;
                prev=M[i][i];
            }
        }
    }
    cout<<"parallel parent tests passed"<<endl;
}

void residual(const Vec& G,const Vec& R,const Vec& Z){
    Vec B[4];
    for(int b=0;b<4;b++){
        for(int i=0;i<k;i++)for(int j=0;j<r;j++)B[b].push_back(R[i*k+b*r+j]);
        CHECK(small(B[b].data(),B[b].size(),sq(135*S)));
    }
    Vec E=mode(mode(G,B[0],2),B[0],2);
    for(I& x:E)x=-I(W(x)*alpha/billion);
    constexpr int m=3*k;
    for(int x:{0,1})for(int y:{0,1}){
        const Vec& block=B[2+x-y];
        Vec A=mode(mode(G,block,x),block,y);
        for(int i=0;i<m*m;i++)E[i]+=A[i];
    }
    CHECK(small(E.data(),E.size(),sq(S*200/1000000)));
    // Gram of the 128 rows, keeping all three quadratic components
    // together. Test each actual first-edge row with one truncation.
    W gram[k][k]={};
    for(int i=0;i<k;i++)for(int j=0;j<=i;j++){
        W sum=0;
        for(int t=0;t<3*m;t++)sum+=W(E[i*3*m+t])*E[j*3*m+t];
        gram[i][j]=gram[j][i]=sum;
    }
    constexpr I scale=1<<14;
    #pragma omp parallel for
    for(int a=0;a<D;a++){
        I z[k];
        for(int i=0;i<k;i++)z[i]=Z[a*k+i]/(S/scale);
        W norm=0;
        for(int i=0;i<k;i++)for(int j=0;j<k;j++)norm+=gram[i][j]*z[i]*z[j];
        CHECK(0<=norm && norm<=sq(W(S)*scale*44/1000000));
    }
    cout<<"rounded first-row contraction <= 0.000044"<<endl;
}

int main(int argc,char** argv){
    CHECK(argc==2);
    ifstream f(argv[1],ios::binary);
    Vec ticks=load(f,n), h=load(f,n), F=load(f,D*r), raw=load(f,d*d);
    Vec Z=load(f,D*k), R=load(f,k*k), Zh=load(f,D*(r-1)), L=load(f,(r-1)*(r-1),256);
    CHECK(f.peek()==EOF);
    Vec G(d*d);
    for(int i=0;i<r;i++)for(int j=0;j<r;j++)for(int a=0;a<3;a++)for(int b=0;b<3;b++){
        G[(3*i+a)*d+3*j+b]=min(raw[(i*r+j)*9+3*a+b], raw[(j*r+i)*9+3*a+b]);
    }
    CHECK(small(G.data(),G.size(),sq(4*S)));
    mesh(ticks,h);
    fits(F,Z,R,Zh,L);
    parent(G,Zh,L);
    residual(G,R,Z);
}
