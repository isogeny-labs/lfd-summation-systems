// Default c >= 20, SELECTOR_FOURTEENTH c >= 16, SELECTOR_SIXTEENTH c >= 18.
#if defined(SELECTOR_OBSTRUCTION) || defined(SELECTOR_MIDDLE) || defined(SELECTOR_AFTER)
#define SELECTOR_SIXTEENTH
#endif
#ifdef SELECTOR_SIXTEENTH
#define SELECTOR_FOURTEENTH
#endif
#ifdef SELECTOR_CYCLE
#define SELECTOR_SIXTEENTH
#include <map>
#endif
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
#ifdef RETUNED_208
constexpr int rays=208;
#else
constexpr int rays=128;
#endif
constexpr int n=12, pairs=rays*(rays+1)/2;
#ifdef SELECTOR_MIDDLE
constexpr int depth=11, first=9;
#elif defined(SELECTOR_AFTER)
constexpr int depth=14, first=11;
#elif defined(SELECTOR_SIXTEENTH)
constexpr int depth=14, first=9;
#elif defined(SELECTOR_FOURTEENTH)
constexpr int depth=10;
#else
constexpr int depth=9;
#endif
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

#ifdef SELECTOR_CYCLE
I cycleCap,cycleDen;
#endif
void combine(Matrix& dst,const Matrix& x,const Matrix& y,const Matrix* parent){
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        W a=0,b=0;
        for(int r=0;r<n;r++){
            a+=W(f[0].a[i][r])*x.a[r][j]+W(f[1].a[i][r])*y.a[r][j];
            if(parent)b+=W(parent->a[i][r])*f[0].a[r][j];
        }
        W v=a/S;
#ifdef SELECTOR_CYCLE
        if(parent)v=(cycleCap*b)/(cycleDen*S)-v;
#elif defined(SELECTOR_MIDDLE)
        if(parent)v=(2481880*b)/(2500000*S)-v;
#elif defined(SELECTOR_AFTER)
        if(parent)v=(2481848*b)/(2500000*S)-v;
#elif defined(SELECTOR_OBSTRUCTION)
        if(parent)v=(2481810*b)/(2500000*S)-v;
#elif defined(SELECTOR_SIXTEENTH)
        if(parent)v=(2481912*b)/(2500000*S)-v;
#elif defined(SELECTOR_FOURTEENTH)
        if(parent)v=(248212*b)/(250000*S)-v;
#else
        if(parent)v=(9929*b)/(10000*S)-v;
#endif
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

#ifdef SELECTOR_FOURTEENTH
// Exact traces for the eight words of length three, in units S^-3.
W shortWord[8][n][n];
constexpr I traceUnit=I(1)<<22;
I projected[8][n][n];
void prepareShort(){
    for(int i=0;i<n;++i)require(signs[i]==1 || signs[i]==-1);
    for(int b=0;b<8;++b)for(int i=0;i<n;++i)for(int j=0;j<n;++j)
        for(int x=0;x<n;++x)for(int y=0;y<n;++y)
            shortWord[b][i][j]+=W(f[b/4].a[i][x])*f[b/2%2].a[x][y]*f[b%2].a[y][j];
    for(int b=0;b<8;++b){
        auto& word=shortWord[b];
        require(word[0][0]>0);
        W norm=0;
        for(int i=0;i<n;++i)for(int j=0;j<n;++j){
            W v=word[j][i]*traceUnit/word[0][0];
            norm+=v<0?-v:v;
            require(norm<(1LL<<26));
            projected[b][i][j]=I(v);
        }
    }
}
bool shortTest(const Matrix& a,I cost){
    I error=traceUnit*cost;
    for(auto& row:a.a)for(I x:row)error+=abs(x);
    for(int b=0;b<8;++b){
        // The transpose in projected gives tr(a F_word) by a dot product.
        // Each truncated coefficient loses less than one unit in absolute value.
        I direct=0,dual=0;
        for(int i=0;i<n;++i){
            I t=0;
            for(int j=0;j<n;++j)t+=a.a[i][j]*projected[b][i][j];
            direct+=t;dual+=signs[i]*t;
        }
        if(min(direct,dual)>error)continue;
        auto& word=shortWord[b];
        W sum=0,twist=0;
        for(int i=0;i<n;++i){
            W t=0;
            for(int j=0;j<n;++j)t+=a.a[i][j]*word[j][i];
            sum+=t;twist+=signs[i]*t;
        }
        if(min(sum,twist)<=cost*word[0][0])return false;
    }
    return true;
}
#endif

bool test(const Matrix& a,int m,I cost,Stats& stats,int level=0){
    stats.visits++;
#ifdef SELECTOR_FOURTEENTH
    stats.deepest=max(stats.deepest,level);
#else
    (void)level;
    stats.deepest=max(stats.deepest,10-m);
#endif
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
#ifdef SELECTOR_FOURTEENTH
    I tail=256*(root(w)+11);
    auto passes=[&](int j){return a.a[0][0]>err+cost+(seam[j]*tail+999)/1000;};
    if(passes(m))return true;
    if(level==15)return false;
    if(m==3){
        if(!shortTest(a,cost))return false;
        if(passes(4))return true;
    }
    int child=max(3,m-1);
    I next=(1023*cost+999)/1000+4+(11*seam[child]+999)/1000;
    for(int bit:{0,1}){
        multiply(p,a,f[bit]);
        if(!test(p,child,next,stats,level+1))return false;
    }
#else
    err+=(seam[m]*256*(root(w)+11)+999)/1000;
    if(a.a[0][0]>err+cost)return true;
    if(!m)return false;
    I next=(1023*cost+999)/1000+4+(11*seam[m-1]+999)/1000;
    for(int bit:{0,1}){
        multiply(p,a,f[bit]);
        if(!test(p,m-1,next,stats))return false;
    }
#endif
    return true;
}

// Four vertices of the square around the circle of quadratic inputs.
#ifdef SELECTOR_SIXTEENTH
bool check(const Form& z,Stats& stats,int m){
#else
bool check(const Form& z,Stats& stats){
#endif
    for(int u:{-1,1})for(int v:{-1,1}){
        int l=64*(1+u),r=25*(1-u);
        Matrix a;
        for(int i=0;i<n;i++)for(int j=0;j<n;j++){
            W t=W(l+r+80*v)*z.a.a[i][j]+W(2*l-2*r)*z.b.a[i][j]+W(l+r-80*v)*z.c.a[i][j];
            W q=t/(W(1)<<28);
            require(q>-(W(1)<<36)&&q<(W(1)<<36));
            a.a[i][j]=I(q);
        }
#ifdef SELECTOR_SIXTEENTH
        if(!test(a,m,80,stats))return false;
#elif defined(SELECTOR_FOURTEENTH)
        if(!test(a,5,32768,stats))return false;
#else
        if(!test(a,10,4096,stats))return false;
#endif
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
#ifndef SELECTOR_SIXTEENTH
Stats total;
I comparisons=0;
#endif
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
#ifdef SELECTOR_SIXTEENTH
    #pragma omp parallel for schedule(static)
#else
    #pragma omp parallel
    {
        Stats stats;
        #pragma omp for schedule(static)
#endif
        for(int r=0;r<pairs;r++){
            Form p,q;
            branch(p,child[0],r,(x+1)&1,0);
            branch(q,child[1],r,x&1,1);
            const Form* t=d?nullptr:&h[x+1][r];
            combine(out[r].a,p.a,q.a,t?&t->a:nullptr);
            combine(out[r].b,p.b,q.b,t?&t->b:nullptr);
            combine(out[r].c,p.c,q.c,t?&t->c:nullptr);
#ifndef SELECTOR_SIXTEENTH
            if(d==depth&&!check(out[r],stats))stats.failures++;
#endif
        }
#ifndef SELECTOR_SIXTEENTH
        #pragma omp critical
        {
            total.visits+=stats.visits;
            total.failures+=stats.failures;
            total.deepest=max(total.deepest,stats.deepest);
        }
    }
    if(d==depth)comparisons+=pairs;
#endif
    return out;
}

#ifdef SELECTOR_SIXTEENTH
// If every contributing child is certified for all longer suffixes,
// inherit positivity on actual words. Otherwise test this row directly.
struct Status{
    int tag=999;
    bool done=false;
    array<unsigned char,pairs> pending;
};
Status flags[depth+1][3];
Stats totals[depth+1];
I groups[depth+1]={},tested[depth+1]={},calls[depth+1]={};

const Status& certify(int d,int x){
    require(first<=d && d<=depth && -(1<<d)<=x && x<=1);
    Status& result=flags[d][(1-x)%3];
    if(result.tag==x)return result;
    result.tag=x;
    calls[d]++;
    const Status *sub[2][2];
    if(d>first){
        int y=(x-(x&1))/2;
        auto& a=certify(d-1,y);
        auto& b=certify(d-1,y+1);
        require(a.tag==y && b.tag==y+1);
        if(a.done && b.done){
            result.done=true;
            return result;
        }
        for(int k:{0,1})for(int i:{0,1}){
            int z=x+1+k-i;
            sub[k][i]=(z-(z&1))/2==y?&a:&b;
        }
    }
    auto& rows=get(d,x);
    groups[d]++;
    I missed=0,count=0,visits=0;
    int deepest=0;
    #pragma omp parallel for schedule(dynamic,32) reduction(+:missed,count,visits) reduction(max:deepest)
    for(int r=0;r<pairs;r++){
        bool need=d==first;
        if(!need){
            // Include even the zero-weight slots.
            for(int k:{0,1})for(int i:{0,1}){
                auto& t=*sub[k][i];
                if(!t.done)for(auto e:rule[r].edges[i][(x+1+k-i)&1])
                    need|=bool(t.pending[e.to]);
            }
        }
        Stats stats;
        bool pending=need && !check(rows[r],stats,17-d);
        result.pending[r]=pending;
        missed+=pending;
        count+=need;
        visits+=stats.visits;
        deepest=max(deepest,stats.deepest);
    }
    tested[d]+=count;
    totals[d].visits+=visits;
    totals[d].failures+=missed;
    totals[d].deepest=max(totals[d].deepest,deepest);
    result.done=missed==0;
    return result;
}
#endif
}
int main(int argc,char** argv){
#ifdef SELECTOR_CYCLE
    require(argc==3 && string(argv[2]).size()==1);
#else
    require(argc==2 || (argc==3 && string(argv[2])=="--sample"));
#endif
    load(argv[1]);
#ifdef SELECTOR_FOURTEENTH
    prepareShort();
#endif
#ifdef SELECTOR_CYCLE
    const char label=argv[2][0];
    int factor,divisor;
    if(label=='A' || label=='B'){
        factor=label=='A'?4:2;
        divisor=5;
        cycleCap=label=='A'?2481680:2481711;
        cycleDen=2500000;
    }else{
        require('0'<=label && label<='8');
        constexpr int offsets[]={581,-113,239,-461,755,-84,98,142,331};
        const int index=label-'0';
        factor=512>>index;
        divisor=513;
        cycleCap=24816940+offsets[index];
        cycleDen=25000000;
    }
    constexpr int last=24;
    // The chosen prefix at d drops to the chosen prefix at d-1.
    // At the shorter depths only a negative direction is needed.
    map<int,Level> prev;
    for(int d=0;d<=last;++d){
        map<int,Level> current;
        for(int carry=-1;carry<=1;++carry){
            int x=carry-int((I(factor)<<d)/divisor);
            Level& out=current[x];
            out.resize(pairs);
            const Level* child[2][2];
            for(int k:{0,1})for(int i:{0,1}){
                int a=x+1+k-i,y=(a-(a&1))/2;
                child[k][i]=d?&prev.at(y):&h[y+1];
            }
            for(int r=0;r<pairs;r++){
                Form p,q;
                branch(p,child[0],r,(x+1)&1,0);
                branch(q,child[1],r,x&1,1);
                const Form* t=d?nullptr:&h[x+1][r];
                combine(out[r].a,p.a,q.a,t?&t->a:nullptr);
                combine(out[r].b,p.b,q.b,t?&t->b:nullptr);
                combine(out[r].c,p.c,q.c,t?&t->c:nullptr);
            }
            if(d==last)cout.write(reinterpret_cast<const char*>(out.data()),pairs*sizeof(Form));
            else for(int r=0;r<pairs;r+=41)
                cout.write(reinterpret_cast<const char*>(&out[r]),sizeof(Form));
        }
        prev.swap(current);
    }
    require(bool(cout));
    return 0;
#endif
#ifdef SELECTOR_OBSTRUCTION
    // Export both complete groups for exact interval tests in Python.
    require(argc==2);
    for(int x:{-14848,-14847}){
        auto& row=get(depth,x);
        cout.write(reinterpret_cast<const char*>(row.data()),pairs*sizeof(Form));
        require(bool(cout));
    }
    return 0;
#endif
    if(argc==3){
        // Text samples for an independent unfolding of short prefixes.
#ifdef SELECTOR_MIDDLE
        for(int d:{0,1,2,9,10,11})for(int x:{-(1<<d),0,1}){
#elif defined(SELECTOR_SIXTEENTH)
        for(int d:{0,1,2,9,12,14})for(int x:{-(1<<d),0,1}){
#elif defined(SELECTOR_FOURTEENTH)
        for(int d:{0,1,2,10})for(int x:{-(1<<d),0,1}){
#else
        for(int d:{0,1,2,9})for(int x:{-(1<<d),0,1}){
#endif
            auto& row=get(d,x);
#ifndef SELECTOR_SIXTEENTH
            require(!total.failures);
#endif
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
#ifdef SELECTOR_SIXTEENTH
#ifdef SELECTOR_AFTER
    int x;
    while(cin>>x){
#else
    for(int x=-(1<<depth);x<=1;x++){
#endif
        if(!certify(depth,x).done)cout<<"unresolved "<<x<<endl;
#ifdef SELECTOR_MIDDLE
        if(x%16==0||x==1)
#elif !defined(SELECTOR_AFTER)
        if(x%256==0||x==1)
#endif
            cout<<x<<" tested "<<tested[first]<<" visits "<<totals[first].visits
                <<" pending "<<totals[first].failures<<" last "<<totals[depth].failures
                <<" elapsed "<<omp_get_wtime()-start<<endl;
    }
    for(int d=first;d<=depth;d++){
        auto& t=totals[d];
        cout<<"depth "<<d<<" groups "<<calls[d]<<" computed "<<groups[d]
            <<" tested "<<tested[d]<<" visits "<<t.visits<<" deepest "<<t.deepest
            <<" pending "<<t.failures<<endl;
#ifndef SELECTOR_AFTER
        require(calls[d]==(1LL<<d)+2);
#endif
    }
#ifdef SELECTOR_AFTER
    require(cin.eof() && calls[depth]>0);
#else
    require(tested[first]==((1LL<<first)+2)*pairs);
#endif
#ifdef SELECTOR_MIDDLE
    cout<<"partial coverage"<<endl;
#else
    require(!totals[depth].failures);
#endif
#else
    for(int x=-(1<<depth);x<=1;x++){
        get(depth,x);
        if(x%16==0||x==1||total.failures)
            cout<<x<<" rows "<<comparisons<<" visits "<<total.visits
                <<" deepest "<<total.deepest<<" failures "<<total.failures
                <<" elapsed "<<omp_get_wtime()-start<<endl;
        if(total.failures)return 1;
    }
#ifdef SELECTOR_FOURTEENTH
    require(comparisons==1026LL*pairs);
#else
    require(comparisons==514LL*pairs);
#endif
#endif
    cout<<"passed"<<endl;
}
