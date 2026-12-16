// Integer comparison for all queue lengths c >= 20.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>
#include <omp.h>

namespace {
using namespace std;
using I=int64_t;
using W=__int128;
using U=uint64_t;
constexpr I scale=I(1)<<58, S=10000000;
constexpr int n=12, pairs=8256, depth=9;
void require(bool ok){if(!ok)throw runtime_error("signed comparison");}

struct Matrix{I a[n][n];};
struct Form{Matrix a,b,c;};
struct Arc{I to,weight;};
struct Rule{Arc edges[2][2][4];};
Matrix f[2],left,right;
I signs[n];
Rule rule[pairs];
using Level=vector<Form>;
Level h[3];

void load(const char* file){
    ifstream in(file,ios::binary);
    auto read=[&](void* dst,size_t size){
        in.read(static_cast<char*>(dst),size);
        require(bool(in));
    };
    read(f,sizeof f);
    read(signs,sizeof signs);
    for(Matrix* m:{&right,&left}){
        m->a[0][0]=S;
        for(int i=1;i<n;i++)read(m->a[i]+1,(n-1)*sizeof(I));
    }
    // The prepared file comes from the companion Python script. Check
    // the bounds needed even before using the fixed-point products.
    auto bound=[](const Matrix& a,I row,I col){
        for(int i=0;i<n;i++){
            W u=0,v=0;
            for(int j=0;j<n;j++){
                W t=a.a[i][j],s=a.a[j][i];
                u+=t<0?-t:t;
                v+=s<0?-s:s;
            }
            require(u<=row && v<=col);
        }
    };
    for(auto& a:f)bound(a,21700000,22200000);
    for(auto a:{&left,&right})bound(*a,S,S);
    for(int i=1;i<n;i++){
        W sum=0;
        for(int j=1;j<n;j++)sum+=abs(right.a[j][i]);
        require(sum<=S/2);
    }
    read(rule,sizeof rule);
    for(auto& row:rule)for(int t:{0,1}){
        I total=0;
        for(int i:{0,1})for(auto e:row.edges[i][i^t]){
            require(0<=e.to && e.to<pairs && 0<=e.weight && e.weight<scale);
            total+=e.weight;
        }
        require(1000*W(total)<218*W(scale));
    }
    for(auto& layer:h){
        layer.resize(pairs);
        read(layer.data(),pairs*sizeof(Form));
        for(auto& z:layer)for(auto m:{&z.a,&z.b,&z.c})
            for(auto& r:m->a)for(I& v:r){
                require(-8000000000000LL<=v && v<=8000000000000LL);
                v=W(v)*scale/2000000000000LL;
            }
    }
    require(in.peek()==EOF);
}

void blend(Matrix& dst,const Matrix* in[8],const I* wt,int count){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        W t=0;
        for(int q=0;q<count;q++)t+=W(in[q]->a[i][j])*wt[q];
        dst.a[i][j]=t/scale;
    }
}

void branch(Form& out,const Level* const child[2],int r,int parity,int k){
    const Matrix *a[8],*b[8],*c[8];
    I wt[8];
    int count=0;
    for(int i:{0,1})for(auto e:rule[r].edges[i][parity^i]){
        if(e.weight==0)continue;
        const Form& src=(*child[i])[e.to];
        a[count]=&src.a;b[count]=&src.b;c[count]=&src.c;
        wt[count++]=e.weight;
    }
    blend(out.a,a,wt,count);
    blend(out.b,b,wt,count);
    blend(out.c,c,wt,count);
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        I x=out.a.a[i][j],y=out.b.a[i][j],z=out.c.a[i][j];
        out.a.a[i][j]=k?4*x:x+2*y+z;
        out.b.a[i][j]=k?-2*(x+y):-2*(y+z);
        out.c.a[i][j]=k?x+2*y+z:4*z;
    }
}

void combine(Matrix& dst,const Matrix& x,const Matrix& y,const Matrix* parent){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        W a=0,b=0;
        for(int r=0;r<n;r++){
            a+=W(f[0].a[i][r])*x.a[r][j]+W(f[1].a[i][r])*y.a[r][j];
            if(parent)b+=W(parent->a[i][r])*f[0].a[r][j];
        }
        W v=a/S;
        if(parent)v=(9929*b)/(10000*S)-v;
        require(-4*scale<=v && v<=4*scale);
        dst.a[i][j]=I(v);
    }
}

// Matrix products used for the tail comparison are in units of 2^-38.
void multiply(Matrix& dst,const Matrix& x,const Matrix& y){
    for(int i=0;i<n;i++){
        I z[n]={};
        for(int r=0;r<n;r++){
            I t=x.a[i][r];
            for(int j=0;j<n;j++)z[j]+=t*y.a[r][j];
        }
        for(int j=0;j<n;j++)dst.a[i][j]=z[j]/S;
    }
}

I root(U x){
    U t=sqrt(double(x));
    require(t<=4000000000ULL && (t+1)*(t+1)>x);
    return I(t+1);
}

I sq(I x){
    // Floor division by 256, including for negative entries.
    I y=(x-(x<0?255:0))/256;
    return y*y;
}

constexpr I seam[]={3317,2276,1559,1064,719,463,321,214,144,99,68};
struct Stats{I visits=0,failures=0;int deepest=0;};

bool test(const Matrix& a,int m,I cost,Stats& stats){
    stats.visits++;
    stats.deepest=max(stats.deepest,10-m);
    Matrix p,q;
    I mask=0;
    for(auto& row:a.a)for(I x:row)mask|=x<0?~x:x;
    require(mask<(I(1)<<36));
    multiply(p,left,a);
    multiply(q,p,right);
    U x=0,y=0,z=0,w=0;
    for(int i=1;i<n;i++){
        x+=sq(q.a[i][0]);y+=sq(q.a[0][i]);
        for(int j=1;j<n;j++){
            z+=sq(q.a[i][j]);
            w+=sq(a.a[i][j]);
        }
    }
    I err=256*(root(x)+root(y)+root(z)+4+4+11)+25;
    err+=(seam[m]*256*(root(w)+11)+999)/1000;
    if(a.a[0][0]>err+cost)return true;
    if(!m)return false;
    I next=(1023*cost+999)/1000+4+(11*seam[m-1]+999)/1000;
    for(int bit:{0,1}){
        multiply(p,a,f[bit]);
        if(!test(p,m-1,next,stats))return false;
    }
    return true;
}

// Four vertices of the square around the circle of quadratic inputs.
bool check(const Form& z,Stats& stats){
    for(int u:{-1,1})for(int v:{-1,1}){
        int l=64*(1+u),r=25*(1-u);
        Matrix a;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            W t=W(l+r+80*v)*z.a.a[i][j]+W(2*l-2*r)*z.b.a[i][j]+W(l+r-80*v)*z.c.a[i][j];
            W q=t/(W(1)<<28);
            require(q>-(W(1)<<36)&&q<(W(1)<<36));
            a.a[i][j]=I(q);
        }
        if(!test(a,10,4096,stats))return false;
    }
    return true;
}

// Each layer needs only the most recent three child groups.
struct Cache{
    array<Level,3> data;
    int tags[3]={999,999,999};
    Level& at(int x){return data[(1-x)%3];}
};
Cache cache[depth+1];
Stats total;
I comparisons=0;
const Level& get(int d,int x){
    if(d<0)return h[x+1];
    auto& entry=cache[d];
    int& tag=entry.tags[(1-x)%3];
    auto& out=entry.at(x);
    if(tag==x)return out;
    tag=x;
    const Level* child[2][2];
    for(int k:{0,1})for(int i:{0,1}){
        int a=x+1+k-i;
        child[k][i]=&get(d-1,(a-(a&1))/2);
    }
    for(int k:{0,1})for(int i:{0,1})if(d>0){
        int a=x+1+k-i,y=(a-(a&1))/2;
        require(cache[d-1].tags[(1-y)%3]==y);
    }
    out.resize(pairs);
    #pragma omp parallel
    {
        Stats stats;
        #pragma omp for schedule(static)
        for(int r=0;r<pairs;r++){
            Form p,q;
            branch(p,child[0],r,(x+1)&1,0);
            branch(q,child[1],r,x&1,1);
            const Form* t=d?nullptr:&h[x+1][r];
            combine(out[r].a,p.a,q.a,t?&t->a:nullptr);
            combine(out[r].b,p.b,q.b,t?&t->b:nullptr);
            combine(out[r].c,p.c,q.c,t?&t->c:nullptr);
            if(d==depth&&!check(out[r],stats))stats.failures++;
        }
        #pragma omp critical
        {
            total.visits+=stats.visits;
            total.failures+=stats.failures;
            total.deepest=max(total.deepest,stats.deepest);
        }
    }
    if(d==depth)comparisons+=pairs;
    return out;
}
}
int main(int argc,char** argv){
    require(argc==2 || (argc==3 && string(argv[2])=="--sample"));
    load(argv[1]);
    if(argc==3){
        // Text samples for an independent unfolding of short prefixes.
        for(int d:{0,1,2,9})for(int x:{-(1<<d),0,1}){
            auto& row=get(d,x);
            require(!total.failures);
            for(int r:{0,1890,8255}){
                cout<<d<<' '<<x<<' '<<r;
                for(auto m:{&row[r].a,&row[r].b,&row[r].c})
                    for(auto& v:m->a)for(I t:v)cout<<' '<<t;
                cout<<'\n';
            }
        }
        return 0;
    }
    double start=omp_get_wtime();
    for(int x=-(1<<depth);x<=1;x++){
        get(depth,x);
        if(x%16==0||x==1||total.failures)
            cout<<x<<" rows "<<comparisons<<" visits "<<total.visits
                <<" deepest "<<total.deepest<<" failures "<<total.failures
                <<" elapsed "<<omp_get_wtime()-start<<endl;
        if(total.failures)return 1;
    }
    require(comparisons==514LL*pairs);
    cout<<"passed"<<endl;
}
