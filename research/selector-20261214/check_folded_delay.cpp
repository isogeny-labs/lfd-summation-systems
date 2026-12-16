// One-change delayed comparison. Use complement and exchange of the linear slots.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

namespace {
constexpr int m=32, pairs=m*(m+1)/2, block=pairs*m;
constexpr Long w0=10000000,w1=9930000;
int pair_id(int i,int j){
    if(i<j) swap(i,j);
    return i*(i+1)/2+j;
}

struct Fold {
    int n,p,states;
    vector<Edge> linear[2][2],square[2][2];
    explicit Fold(int c,int sign):n(1<<c),p(n+sign),states(n+p+1){
        for(int b:{0,1})for(int bit:{0,1}){
            linear[b][bit]=build({0,105,180,236,294,324,360,390,432,454,480,509,540,573,623,660,720},bit,false);
            square[b][bit]=build({0,120,180,240,288,324,360,390,412,450,480,514,540,576,617,660,720},bit,true);
            for(auto v:{&linear[b][bit],&square[b][bit]}){
                if(int(v->size())!=m)throw logic_error("mesh");
                if(b)for(auto& e:*v){
                    e.l=(m-e.l)%m;
                    e.r=(m-e.r)%m;
                }
            }
        }
    }
    template<class T>
    void apply(const T* f,T* g)const{
        constexpr bool pilot=is_same_v<T,float>;
        #pragma omp parallel
        {
            vector<T> tmp(block),sum(2*block);
            #pragma omp for schedule(static)
            for(int u=0;u<states;++u){
                auto out=g+size_t(u)*block;
                for(int b:{0,1}){
                    for(int k:{0,1}){
                        int last=-1;
                        for(int i:{0,1}){
                            int j=(u+i+k)%2;
                            int e=(u-i+j+p*k)/2;
                            if(b)e=states-1-e;
                            if(e<0 || e>=states)throw logic_error("child");
                            if(e!=last){
                                const T* src=f+size_t(e)*block;
                                for(int a=0;a<block;a+=m)for(int z=0;z<m;z++){
                                    auto [l,r,x,y]=square[b][k][z];
                                    if constexpr(pilot)
                                        tmp[a+z]=float(x)/Q*src[a+l]+float(y)/Q*src[a+r];
                                    else tmp[a+z]=Word((x*src[a+l]+y*src[a+r]+Q-1)/Q);
                                }
                                last=e;
                            }
                            for(int x=0;x<m;x++)for(int y=0;y<=x;y++){
                                auto [l,r,L,R]=linear[b][i][x];
                                auto [a,d,A,B]=linear[b][1-j][y];
                                const T *ll=&tmp[pair_id(l,a)*m], *lr=&tmp[pair_id(l,d)*m];
                                const T *rl=&tmp[pair_id(r,a)*m], *rr=&tmp[pair_id(r,d)*m];
                                auto dest=&sum[block*k+pair_id(x,y)*m];
                                for(int z=0;z<m;z++){
                                    if constexpr(pilot){
                                        float left=float(A)/Q*ll[z]+float(B)/Q*lr[z];
                                        float right=float(A)/Q*rl[z]+float(B)/Q*rr[z];
                                        dest[z]=(i?dest[z]:0)+(float(L)/Q*left+float(R)/Q*right);
                                    }else{
                                        Long left=(A*ll[z]+B*lr[z]+Q-1)/Q;
                                        Long right=(A*rl[z]+B*rr[z]+Q-1)/Q;
                                        dest[z]=(i?dest[z]:0)+Word((L*left+R*right+Q-1)/Q);
                                    }
                                }
                            }
                        }
                    }
                    Long den=b?w1:w0;
                    for(int t=0;t<block;t++){
                        T high=max(sum[t],sum[t+block]),low=min(sum[t],sum[t+block]);
                        T v;
                        if constexpr(pilot)v=(float(w0)/den*high+float(w1)/den*low)*0.04f;
                        else v=Word((w0*high+w1*low+den-1)/den);
                        out[t]=b?max(out[t],v):v;
                    }
                }
            }
        }
    }
    void run(int steps)const{
        size_t count=size_t(states)*block;
        vector<float> f(count,1);
        {
            vector<float> g(count);
            for(int t=1;t<=steps;t++){
                apply(f.data(),g.data());
                if(t%8==0 || t==steps){
                    double peak=0;
                    for(size_t j=0;j<count;j+=1531)peak=max(peak,25.*g[j]/f[j]);
                    cout<<p<<" trial "<<t<<" sampled "<<fixed<<peak<<endl;
                }
                f.swap(g);
            }
        }
        double top=*max_element(f.begin(),f.end());
        vector<Word> h(count);
        for(size_t i=0;i<count;i++){
            double value=double(f[i])*scale/top;
            if(!(1<=value && value<=scale))throw logic_error("candidate");
            h[i]=Word(value);
        }
        vector<float>().swap(f);
        vector<Word> g(count);
        apply(h.data(),g.data());
        Long upper=0;
        for(size_t i=0;i<count;i++)upper=max(upper,Long(1000000)*g[i]/h[i]+1);
        cout<<p<<" entries "<<count<<" bound "<<upper<<"/1000000"<<endl;
        if(upper>24822500)throw logic_error("upper");
    }
};
}

int main(int argc,char**argv){
    if(argc==2 && string(argv[1])=="--sample"){
        // One complete update on a synthetic table for the independent checker.
        Fold op(2,1);
        vector<Word> f(size_t(op.states)*block),g(f.size());
        for(size_t i=0;i<f.size();i++)f[i]=1+(i*1000033+4321)%scale;
        op.apply(f.data(),g.data());
        cout.write(reinterpret_cast<const char*>(g.data()),sizeof(Word)*g.size());
        return cout?0:1;
    }
    if(argc!=2 || (string(argv[1])!="14" && string(argv[1])!="15"))
        throw logic_error("expected 14, 15 or --sample");
    int c=string(argv[1])=="14"?14:15;
    for(int sign:{1,-1})Fold(c,sign).run(44);
}
