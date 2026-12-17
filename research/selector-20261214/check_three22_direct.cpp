// Expand every folded entry in the original rectangular coordinates.
#include <fstream>
#define SELECTOR_QUADRATIC
#define SELECTOR_SMALL_TEST
#include "check_adaptive.cpp"

int main(int argc,char** argv) {
    if(argc!=2)throw logic_error("pass binary update");
    constexpr int M=8,N=32,A=16,S=N+4,H=8,block=(M*(M+1)/2)*M;
    Delayed op(3,1,9,{
        10000000,9779693,9896844,9881628,9940830,9837904,9935473,9843208,
        9974495,9804700,9920097,9858465,9955657,9823253,9924572,9854020},M);
    if(op.A!=A || op.S!=S || op.H!=H || op.n!=N)throw logic_error("dimensions");
    vector<Word> full(size_t(op.states)*op.U),out(full.size()),got(size_t(op.states/2)*block);
    ifstream stream(argv[1],ios::binary);
    if(!stream.read(reinterpret_cast<char*>(got.data()),sizeof(Word)*got.size()) ||
       stream.peek()!=EOF)throw logic_error("sample length");
    auto id=[](int a,int u,int h,int x,int y,int z){
        return (((((a*S+u)*H+h)*M+x)*M+y)*M+z);
    };
    auto J=[](int x){return (M-x)%M;};
    // Reconstruct the synthetic table without pair indices. The second
    // linear coordinate is reflected. Complement all three at high a.
    size_t i=0;
    for(int a=0;a<A/2;a++)for(int u=0;u<S;u++)for(int h=0;h<H;h++)
    for(int x=0;x<M;x++)for(int y=0;y<=x;y++)for(int z=0;z<M;z++){
        Word v=1+(Long(i)*1000033+4321)%scale;
        full[id(a,u,h,x,J(y),z)]=full[id(a,u,h,y,J(x),z)]=v;
        full[id(A-1-a,S-1-u,h,J(x),y,J(z))]=full[id(A-1-a,S-1-u,h,J(y),x,J(z))]=v;
        ++i;
    }
    if(i!=got.size() || find(full.begin(),full.end(),0)!=full.end())throw logic_error("expansion");
    // Expand the original carry recurrence at c=15 with w=5. The
    // two prediction windows are disjoint here, so all choices occur.
    constexpr int D=9,C=15,B=1<<C;
    auto label=[](int t,int d) {
        int value=0;
        for(int l=d-3;l<=d;l++)value=2*value+(((t>>l)^(t>>(l-1)))&1);
        return value;
    };
    auto blend=[](Edge e,Long a,Long b) {
        Long x=e.u*a+e.v*b;
        return x/Q+(x%Q!=0);
    };
    auto image=[&](const Word* f,Edge x,Edge y,Edge z) {
        auto row=[&](int a) {
            auto col=[&](int b) {
                auto data=f+(a*M+b)*M;
                return blend(z,data[z.l],data[z.r]);
            };
            return blend(y,col(y.l),col(y.r));
        };
        return blend(x,row(x.l),row(x.r));
    };
    int branches=0;
    for(int a=0;a<A;a++)for(int u=0;u<S;u++)for(int h=0;h<H;h++){
        auto dst=out.data()+id(a,u,h,0,0,0);
        for(int b:{0,1})for(int g:{0,1}){
            int s=min(4,u),t=u-s+N*a+(b<<D),bit=0;
            for(int j=0;j<3;j++){
                bit^=(h>>j)&1;
                t+=bit<<(C-2-j);
            }
            if(t/N%A!=a || s+t%N!=u || label(t,C-1)%H!=h || t/(1<<D)%2!=b)
                throw logic_error("unfolded target");
            array<Long,M*M*M> sum{};
            for(int i:{0,1})for(int j:{0,1})for(int k:{0,1}){
                int raw=s+t+B*g-i+j+(3+5*B)*k;
                if(raw%2)continue;
                int carry=(s+t%2-i+j+3*k)/2,T=(raw/2-carry)%B;
                if(carry<0 || carry>4 || T<0 || T>=B)throw logic_error("child");
                int incoming=label(T,C-1);
                auto f=full.data()+id(T/N%A,carry+T%N,incoming%H,0,0,0);
                for(int x=0;x<M;x++)for(int y=0;y<M;y++)for(int z=0;z<M;z++)
                    sum[(x*M+y)*M+z]+=op.W[incoming]*image(f,op.linear[i][x],
                        op.linear[j][y],op.square[k][z]);
                ++branches;
            }
            Long w=op.W[label(t,D)];
            for(int j=0;j<M*M*M;j++)dst[j]=max(dst[j],Word(sum[j]/w+(sum[j]%w!=0)));
        }
    }
    vector<Word> standard(full.size());
    op.apply(full.data(),standard.data());
    if(out!=standard || branches!=73728)throw logic_error("expanded recurrence");
    cout<<branches<<" raw branches and "<<out.size()<<" rectangular maxima matched"<<endl;
    i=0;
    for(int a=0;a<A/2;a++)for(int u=0;u<S;u++)for(int h=0;h<H;h++)
    for(int x=0;x<M;x++)for(int y=0;y<=x;y++)for(int z=0;z<M;z++){
        // Compare in the retained order. Swapping slots would also
        // exchange the order of the two upward roundings.
        if(got[i]!=out[id(a,u,h,x,J(y),z)] ||
           got[i]!=out[id(A-1-a,S-1-u,h,J(x),y,J(z))])
           throw logic_error("folded delayed maximum");
        ++i;
    }
    cout<<i<<" folded maxima and their complements matched"<<endl;
}
