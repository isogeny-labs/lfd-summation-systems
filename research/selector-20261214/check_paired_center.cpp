// Use one table during candidate generation, and recompute only the
// rounding of the inputs while verifying the fixed integer comparison.
#include <omp.h>
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"

namespace {
struct RowMap {
    int v[2][2];
    bool flip[2][2];
    const Stencil* st[2][2];
    RowMap(const Transfer& op,int p,int t) {
        for(int k:{0,1})for(int i:{0,1}){
            int j=(t+i+k)%2,u=(t-i+j+p*k)/2;
            bool b=u>p/2;
            flip[k][i]=b;
            v[k][i]=b?p-u:u;
            st[k][i]=op.maps[b][i][j].data();
        }
    }
    template<class T>
    auto eval(const T* src[2][2],int r)const{
        using V=conditional_t<is_same_v<T,Real>,Real,Wide>;
        V sum{};
        for(int k:{0,1}){
            V pair{};
            for(int i:{0,1}){
                V v=st[k][i][r](src[k][i]);
                if(flip[k][i])swap(v.a,v.c);
                pair=pair+v;
            }
            sum=sum+pair.push(k);
        }
        return sum;
    }
};

using Row=vector<Real>;
using Table=vector<Row>;

// For t=2u and 2u+1 the only source rows are u,n-1-u,
// u+1 and n-u. Save both exterior neighbors at thread boundaries.
void sweep(const Transfer& op,int p,Table& f,Table& g){
    const int n=(p+1)/2, blocks=(n+1)/2;
    #pragma omp parallel
    {
        int id=omp_get_thread_num(),threads=omp_get_num_threads();
        int first=id*blocks/threads,last=(id+1)*blocks/threads;
        Row prev,edge,even(op.pairs),odd(op.pairs);
        if(first<last && first>0)prev=f[n-first];
        if(first<last && last<blocks)edge=f[last];
        #pragma omp barrier
        for(int u=first;u<last;++u){
            int right=n-1-u;
            for(int t=2*u;t<min(n,2*u+2);++t){
                RowMap m(op,p,t);
                const Real* src[2][2];
                for(int k:{0,1})for(int i:{0,1}){
                    int v=m.v[k][i];
                    const Row* row=nullptr;
                    if(v==u || v==right)row=&f[v];
                    else if(v==n-u)row=&prev;
                    else if(v==u+1)row=(v==last?&edge:&f[v]);
                    if(!row || int(row->size())!=op.pairs)throw logic_error("neighbor");
                    src[k][i]=row->data();
                }
                Real* out=(t%2?odd:even).data();
                for(int r=0;r<op.pairs;++r)out[r]=m.eval(src,r)*0.04f;
            }
            g[2*u].swap(even);
            even.swap(f[u]);
            if(right!=u){
                g[2*u+1].swap(odd);
                prev.swap(f[right]);
                odd.swap(f[right]);
                if(odd.empty())odd.resize(op.pairs);
            }
        }
    }
    f.swap(g);
}

void verify(const Transfer& op,int p,const Table& f,int cap){
    double top=0;
    for(auto& row:f)for(auto v:row)top=max(top,double(max(v.a,v.c)));
    if(!(top>0))throw logic_error("scale");
    auto integer=[&](double x){
        double y=x*unit/top;
        if(!(abs(y)<=unit))throw logic_error("range");
        return int32_t(y);
    };
    I passed=0;
    #pragma omp parallel reduction(+:passed)
    {
        vector<Entry> buf(static_cast<size_t>(5)*op.pairs);
        auto convert=[&](int t,int index){
            Entry* out=buf.data()+size_t(index)*op.pairs;
            for(int r=0;r<op.pairs;++r){
                auto v=f[t][r];
                out[r]={integer(v.a),integer(v.b),integer(v.c)};
            }
            return out;
        };
        #pragma omp for schedule(static)
        for(int t=0;t<=p/2;++t){
            RowMap m(op,p,t);
            const Entry* src[2][2];
            for(int k:{0,1})for(int i:{0,1})src[k][i]=convert(m.v[k][i],2*k+i);
            auto parent=convert(t,4);
            for(int r=0;r<op.pairs;++r){
                Wide sum=m.eval(src,r);
                auto q=parent[r];
                Wide h={q.a,q.b,q.c};
                if(positive(h) && positive(h*cap+sum*(-10000)))++passed;
            }
        }
    }
    if(passed!=I((p+1)/2)*op.pairs)throw logic_error("integer bound");
    cout<<p<<" passed "<<passed<<" comparisons at "<<cap<<"/10000"<<endl;
}

void run(const Transfer& op,int p,int steps,bool test,int cap=248169){
    int n=(p+1)/2;
    Table f(n),g(n);
    for(auto& row:f)row.assign(op.pairs,Real{1,-0.4384471872f,1});
    for(int it=1;it<=steps;++it){
        Table old;
        if(test)old=f;
        sweep(op,p,f,g);
        if(test){
            for(int t=0;t<n;++t)for(int r=0;r<op.pairs;++r){
                Real sum{};
                for(int k:{0,1}){
                    Real pair{};
                    for(int i:{0,1}){
                        int j=(t+1+i+k)&1;
                        int v=(t-i+(1-j)+p*k)/2;
                        bool b=v>=n;
                        Real q=op.maps[b][i][1-j][r](old[min(v,p-v)].data());
                        if(b)swap(q.a,q.c);
                        pair=pair+q;
                    }
                    sum=sum+pair.push(k);
                }
                Real z=sum*0.04f,y=f[t][r];
                if(z.a!=y.a || z.b!=y.b || z.c!=y.c)throw logic_error("pilot mismatch");
            }
        }
        if(it%8==0||it==steps)cout<<p<<" sweep "<<it<<endl;
    }
    if(!test)verify(op,p,f,cap);
}
}

int main(int argc,char** argv){
    if(argc==2 && string(argv[1])=="--sample"){
        Transfer op(center_grid(96));
        Transfer outer(outer_endpoint_grid());
        for(int p:{3,5,11,13,31,33,63,65}){
            run(op,p,4,true);
            run(outer,p,4,true);
        }
        cout<<"paired rows passed"<<endl;
        return 0;
    }
    if(argc==2 && string(argv[1])=="--outer129"){
        Transfer op(outer_endpoint_grid());
        for(int sign:{-1,1})run(op,(1<<17)+sign,80,false,248161);
        return 0;
    }
    if(argc!=1)throw logic_error("use no arguments, --outer129 or --sample");
    Transfer op(center_grid(96));
    for(int sign:{-1,1})run(op,(1<<19)+sign,76,false);
}
