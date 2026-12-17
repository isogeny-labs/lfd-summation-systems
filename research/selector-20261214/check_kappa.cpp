// Test the second trace for twisted Gram matrices. See also sixteenth_slope.md.
#define TWISTED_TRACE
#include "trace_modes.hpp"

void parent(const Vec& G,const Vec& Zh,const Vec& L,bool extra,bool three){
    Vec B(static_cast<size_t>(r)*r);
    B[0]=S;
    for(int i=1;i<r;i++)for(int j=1;j<r;j++)B[i*r+j]=L[(i-1)*(r-1)+j-1];
    CHECK(small(B.data(),B.size(),sq(400*S)));
    Vec A=mode(mode(G,B,2),B,2);
    W budget=sq(S*(three ? 96 : 110)/1000);
    for(int i=3;i<d;i++)for(int j=3;j<d;j++){
        budget-=sq(A[i*d+j]);
        CHECK(budget>=0);
    }
    for(int a=0;a<D;a++){
        W K[3][3];
        for(int i=0;i<3;i++)for(int j=0;j<3;j++){
            W y=W(A[i*d+j])*S;
            for(int t=1;t<r;t++)y+=W(2)*Zh[a*(r-1)+t-1]*A[(3*t+i)*d+j];
            CHECK(-3*sq(S)<y && y<3*sq(S));
            K[i][j]=y;
        }
        // Diagonal dominance after embedding the two quadratic slots.
        for(int i=0;i<4;i++){
            W lower=0, upper=0;
            for(int j=0;j<4;j++){
                int x=(i&1)+(j&1), y=(i>>1)+(j>>1);
                W v=K[x][y]*(x==1?12:17)*(y==1?12:17);
                upper+=(v<0) ? -v : v;
                lower+=(i==j || v<0) ? v : -v;
            }
            CHECK(100*upper<121*17*17*sq(S));
            CHECK(100*lower>(three ? 78 : extra ? 60 : 73)*17*17*sq(S));
        }
    }
}

void residual(const vector<Vec>& G, const Vec& R, int u, I scale){
    Vec B[3];
    for(int b=0;b<3;b++){
        for(int i=0;i<k;i++)for(int j=0;j<r;j++)B[b].push_back(R[i*k+b*r+j]);
        CHECK(small(B[b].data(),B[b].size(),sq(400*S)));
    }
    for(int a=-u;a<u;a++){
        Vec E=mode(mode(G[a+u],B[0],2),B[0],2);
        for(I& x:E)x=-I(W(x)*scale/billion);
        for(int x:{0,1})for(int y:{0,1}){
            int sum=a+u*(x-y), t=(sum+2*u)%2, child=(sum-t)/2;
            CHECK(-u<=child && child<u);
            const Vec& block=B[t+1];
            Vec A=mode(mode(G[child+u],block,x),block,y);
            for(int i=0;i<9*k*k;i++)E[i]+=A[i];
        }
        CHECK(small(E.data(),E.size(),sq(W(S)*32/10000)));
    }
}

int main(int argc,char** argv){
    const string mode=argc==3 ? argv[2] : "";
    const bool pair_test=mode=="--order255";
    const bool extra=mode=="--sixteenth" || pair_test;
    const bool sharpen=mode=="--sharpen";
    CHECK(argc==2 || (argc==3 && (extra || sharpen)));
    const vector<int> multipliers=pair_test ? vector<int>{255,257}
        : extra ? vector<int>{31,33,85} : vector<int>{3,5,7,9,11,15,17,21,43,63,65};
    ifstream f(argv[1],ios::binary);
    Vec ticks=load(f,n), h=load(f,n), F=load(f,D*r);
    mesh(ticks,h);
    for(int u:multipliers){
        I scale=load(f,1)[0];
        const I cap=extra ? 1002200000 : (sharpen && u!=3) ? 1004500000 : 1005600000;
        CHECK(0<scale && scale<=cap);
        vector<Vec> G(static_cast<size_t>(2)*u,Vec(static_cast<size_t>(d)*d));
        for(auto& core:G){
            Vec raw=load(f,d*d);
            for(int i=0;i<r;i++)for(int j=0;j<r;j++)for(int a=0;a<3;a++)for(int b=0;b<3;b++){
                core[(3*i+a)*d+3*j+b]=min(raw[(i*r+j)*9+3*a+b], raw[(j*r+i)*9+3*a+b]);
            }
            CHECK(small(core.data(),core.size(),sq(4*S)));
        }
        Vec Z=load(f,D*k), R=load(f,k*k,128), Zh=load(f,D*(r-1)), L=load(f,(r-1)*(r-1),128);
        fits(F,Z,R,Zh,L);
        for(auto& core:G)parent(core,Zh,L,extra,sharpen && u==3);
        residual(G,R,u,scale);
        cout<<"u="<<u<<" alpha*10^9="<<scale<<" passed "<<2*u<<" coarse carries"<<endl;
    }
    CHECK(f.peek()==EOF);
}
