// Verify all tails with a specified seven- or nine-bit prefix, at one x and local cap.
#define SELECTOR_CYCLE
#define main signed_main
#include "check_signed_difference.cpp"
#undef main
#include "corner_schur.hpp"
namespace {
constexpr I unit=I(1)<<34;
struct Word{
    Eleven T;
    I Y[7][12];
};
Word word[512];

void prepare(const char* path){
    ifstream in(path);
    auto read=[&](I& a){require(bool(in>>a) && -unit<=a && a<=unit);};
    for(auto matrix:{&L,&R})for(auto& row:*matrix){
        I total=0;
        for(I& a:row){read(a);total+=abs(a);}
        require(total<(matrix==&L?11:18)*256);
    }
    for(auto& a:word){
        for(auto& row:a.T)for(I& v:row)read(v);
        for(auto& row:a.Y)for(I& v:row)read(v);
    }
    in>>ws;
    require(in.eof());
}
I test_word(const Matrix& P,I s,const Word& a){
    auto base=[&](int i,int j){
        W sum=0;
        for(int k=0;k<n;k++)sum+=W(P.a[i][k])*a.Y[j][k];
        return I(sum/unit);
    };
    W h=0,e=0,u=0;
    for(int i=0;i<n;i++){
        if(i)h+=square(base(i,0));
        for(int j=0;j<11;j++){
            W sum=0;
            for(int k=0;k<11;k++)sum+=W(P.a[i][1+k])*a.T[k][j];
            (i?e:u)+=square(I(sum/unit));
        }
    }
    auto schur=[&](int m){return I((W(m)*s+999999)/1000000);};
    I lower=base(0,0)-up(u)-schur(1094);
    for(int j=0;j<7;j++)
        lower=min(lower,base(0,j)-schur(j==0?3725:j<3?2652:1836));
    return lower-up(h)-up(e)-128;
}
}
#ifdef RETUNED_208
#include <set>
namespace {
struct Step {int child[2][2], parity[2];};

// Expand an actual carry and prefix. The low prefix bit is oldest and
// the marker is 0. No floor-halving formula or cache tags are used.
Step expand(int d,int x){
    Step step{};
    bool first=true;
    for(int s=-1;s<=1;++s){
        int p=s-x;
        if(p<0 || p>=(1<<d))continue;
        for(int k:{0,1})for(int i:{0,1}){
            int a=s+1+k-i-(p&1);
            int j=(a+2)%2;
            int t=(a-j)/2;
            require(-1<=t && t<=1 && 2*t+j==a);
            int y=t-(p>>1);
            if(!first)require(step.child[k][i]==y);
            if(!first || i==1)require(step.parity[k]==(i^j));
            step.child[k][i]=y;
            step.parity[k]=i^j;
        }
        first=false;
    }
    require(!first);
    return step;
}

Level direct(int x){
    set<int> groups[13];
    groups[12].insert(x);
    for(int d=12;d>0;--d)for(int a:groups[d]){
        Step step=expand(d,a);
        for(auto& branch:step.child)for(int y:branch)groups[d-1].insert(y);
    }
    map<int,Level> input;
    for(int d=0;d<=12;++d){
        map<int,Level> output;
        require(groups[d].size()<=3);
        for(int a:groups[d]){
            Step step=expand(d,a);
            const Level* child[2][2];
            for(int k:{0,1})for(int i:{0,1}){
                int y=step.child[k][i];
                child[k][i]=d?&input.at(y):&h[y+1];
            }
            Level& out=output[a];
            out.resize(pairs);
            for(int r=0;r<pairs;++r){
                Form p,q;
                branch(p,child[0],r,step.parity[0],0);
                branch(q,child[1],r,step.parity[1],1);
                const Form* t=d?nullptr:&h[a+1][r];
                combine(out[r].a,p.a,q.a,t?&t->a:nullptr);
                combine(out[r].b,p.b,q.b,t?&t->b:nullptr);
                combine(out[r].c,p.c,q.c,t?&t->c:nullptr);
            }
        }
        input.swap(output);
    }
    return move(input.at(x));
}
}
#endif

int main(int argc,char** argv){
    bool nine=argc==7 && string(argv[6])=="--nine";
    require(argc==6 || nine);
    int countWords=nine?1:4;
    load(argv[1]);prepare(argv[2]);
    int x=stoi(argv[3]),q=stoi(argv[4]);
    cycleCap=stoi(argv[5]);cycleDen=25000000;
    require(-4096<=x && x<=1 && 0<=q && q<512/countWords && cycleCap>0 && cycleCap<cycleDen);
#ifdef RETUNED_208
    auto forms=direct(x);
#else
    auto& forms=get(12,x);
#endif
    I low=I(1)<<60;
    int count=0;
    for(auto& f:forms)for(int u:{-1,1})for(int v:{-1,1}){
        Matrix P;
        I s=prepare_form(f,u,v,P);
        for(int j=countWords*q;j<countWords*(q+1);j++){
            low=min(low,test_word(P,s,word[j]));
            ++count;
        }
    }
    cout<<count<<" checks, minimum "<<low<<" ticks"<<endl;
    require(low>0 && count==pairs*4*countWords);
}
