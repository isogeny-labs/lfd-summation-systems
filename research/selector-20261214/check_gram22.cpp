// Uniform local bounds at delay >=22. See gram22.md for error allowances.
#include <cfenv>
#include <limits>
#define SELECTOR_CYCLE
#define main signed_main
#include "check_signed_difference.cpp"
#undef main
#include "suffix_engine.hpp"
#include "corner_schur.hpp"

#ifdef __FAST_MATH__
#error "Use ordinary binary64 arithmetic"
#endif
static_assert(std::numeric_limits<double>::is_iec559 && std::numeric_limits<double>::digits==53);
namespace {
constexpr int width=512, nominal=24817000;
using Row=array<double,width>;
alignas(64) Row Y[7][12],H[78],E[66];
void prepare(const char* file){
    ifstream in(file);
    auto read=[&](){
        I a;
        require(bool(in>>a) && -(I(1)<<52)<=a && a<=(I(1)<<52));
        return a;
    };
    for(auto matrix:{&L,&R})for(auto& row:*matrix){
        I total=0;
        for(I& a:row){a=read();total+=abs(a);}
        require(total<(matrix==&L?11:18)*256);
    }
    for(int q=0;q<width;q++){
        auto gram=[&](Row* out,int size,double unit){
            int t=0;
            for(int i=0;i<size;i++)for(int j=0;j<size;j++){
                I a=read();
                if(j<=i)out[t++][q]=double(a)*unit*(i==j?1:2);
            }
        };
        gram(H,12,0x1p-52);
        gram(E,11,0x1p-61);
        for(auto& list:Y)for(auto& row:list)row[q]=double(read())*0x1p-52;
    }
    in>>ws;
    require(in.eof());
}

// Four corners, both the nominal difference and its slope. Tile the
// 512 columns to reuse each input row without reordering any dot.
constexpr int batch=8;
struct Block{
    double g[78][batch],d[66][batch],b[66][batch],a[12][batch],schur[batch],guard[batch];
    void fill(int k,const Form& f,int u,int v,const Form* subtract){
        Matrix P;
        schur[k]=double(prepare_form(f,u,v,P,subtract));
        I peak=1;
        for(auto& row:P.a)for(I val:row)peak=max(peak,abs(val));
        guard[k]=64+double(peak)*0x1p-19;
        double p[n][n];
        for(int i=0;i<n;i++)for(int j=0;j<n;j++)p[i][j]=double(P.a[i][j]);
        int t=0,r=0;
        for(int i=0;i<n;i++){
            a[i][k]=p[0][i];
            for(int j=0;j<=i;j++){
                double z=0;
                for(int l=1;l<n;l++)z+=p[l][i]*p[l][j];
                g[t++][k]=z;
                if(j>0){
                    d[r][k]=z;
                    b[r++][k]=p[0][i]*p[0][j];
                }
            }
        }
    }
};
constexpr int tile=32;
using Tile=double[batch][tile];
template<int K>
inline void dots(const double (&coef)[K][batch],const Row* tab,int start,Tile& out){
    for(int k=0;k<batch;k+=4){
        double z[4][tile]={};
        for(int i=0;i<K;i++){
            const double* p=tab[i].data()+start;
            for(int r=0;r<4;r++){
                #pragma omp simd
                for(int j=0;j<tile;j++)z[r][j]+=p[j]*coef[i][k+r];
            }
        }
        for(int r=0;r<4;r++)copy_n(z[r],tile,out[k+r]);
    }
}

void update(const Block& m,Row& worst){
    for(int start=0;start<width;start+=tile){
        alignas(64) Tile h,e,u,base[7],lo,hi;
        dots(m.g,H,start,h);
        dots(m.d,E,start,e);
        dots(m.b,E,start,u);
        for(int i=0;i<7;i++)dots(m.a,Y[i],start,base[i]);
        for(int k=0;k<batch;k++){
            double s=m.schur[k]/1000000;
            #pragma omp simd
            for(int j=0;j<tile;j++){
                double x=sqrt(max(0.,h[k][j]))+sqrt(max(0.,e[k][j]))+m.guard[k];
                double y=max(sqrt(max(0.,u[k][j]))+1094*s,3725*s);
                double a=base[0][k][j]-y,b=base[0][k][j]+y;
                for(int i=1;i<7;i++){
                    double z=(i<3?2652:1836)*s;
                    a=min(a,base[i][k][j]-z);
                    b=max(b,base[i][k][j]+z);
                }
                lo[k][j]=a-x;
                hi[k][j]=b+x;
            }
        }
        double least=0x1p50;
        for(int k=0;k<batch;k+=2){
            #pragma omp simd reduction(min:least)
            for(int j=0;j<tile;j++){
                double f=lo[k][j],d=lo[k+1][j];
                least=min(least,d);
                double rate=-1000000*f/(f>0?hi[k+1][j]:d);
                worst[start+j]=max(worst[start+j],rate);
            }
        }
        require(least>0);
    }
}
void verify(int x){
    cycleDen=25000000;
    cycleCap=nominal;
    auto& a=eng[0].eval(12,x);
    cycleCap=nominal-1000000;
    auto& b=eng[1].eval(12,x);
    Row worst;
    worst.fill(-1000000);
    #pragma omp parallel if(pairs>8256)
    {
        Row part;
        part.fill(-1000000);
        #pragma omp for schedule(static)
        for(int r=0;r<pairs;r++){
            Block m;
            int k=0;
            for(int u:{-1,1})for(int v:{-1,1}){
                m.fill(k++,a[r],u,v,nullptr);
                m.fill(k++,a[r],u,v,&b[r]);
            }
            update(m,part);
        }
        #pragma omp critical
        for(int i=0;i<width;i++)worst[i]=max(worst[i],part[i]);
    }
    cout<<x;
    for(double v:worst){
        require(abs(v)<0x1p24);
        cout<<" "<<nominal+I(ceil(v+0x1p-20));
    }
    cout<<endl;
}
}
int main(int argc,char** argv){
    require(argc==5 && fegetround()==FE_TONEAREST);
    load(argv[1]);
    prepare(argv[2]);
    int lo=stoi(argv[3]),hi=stoi(argv[4]);
    require(-4096<=lo && lo<=hi && hi<=1);
    for(int x=lo;x<=hi;x++)verify(x);
    cerr<<"range "<<lo<<" "<<hi<<" verified "<<I(hi-lo+1)*pairs*4*width<<endl;
}
