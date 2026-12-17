// Scalar four-change comparison at the center 3. See classes22.md.
#define SELECTOR_QUADRATIC
#define SELECTOR_SMALL_TEST
#include "check_adaptive.cpp"

namespace {
constexpr Long weights[16]={
    10000000,9779693,9896844,9881628,9940830,9837904,9935473,9843208,
    9974495,9804700,9920097,9858465,9955657,9823253,9924572,9854020};
int pair_id(int i,int j){
    if(i<j) swap(i,j);
    return i*(i+1)/2+j;
}

template<int m>
struct Fold {
    static constexpr int p=3,states=8*36*8,block=m*(m+1)/2*m;
    vector<Edge> linear[2][2],square[2][2];
    Fold(){
        Grid grid=nodes(m,false);
        for(int b:{0,1})for(int bit:{0,1}){
            linear[b][bit]=build(grid[0],bit,false);
            square[b][bit]=build(grid[1],bit,true);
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
            vector<T> tmp(block),sum(4*block);
            #pragma omp for schedule(static)
            for(int group=0;group<states/2;++group){
                int low=group%4,u=group/4%36,a=group/4/36;
                for(int b:{0,1}){
                    int next=b ? 7-a/2 : a/2;
                    int pattern=0;
                    for(int v=a+16*b,j=0;j<4;j++,v/=2)
                        pattern=2*pattern+((v^(v/2))&1);
                    Long den=weights[pattern];
                    for(int k:{0,1})for(int t:{0,1}){
                        int last=-1;
                        for(int i:{0,1}){
                            int j=(u+i+k)%2;
                            int e=(u-i+j+p*k)/2+16*(a%2);
                            if(b)e=35-e;
                            if(e<0 || e>=36)throw logic_error("child");
                            if(e!=last){
                                const T* src=f+size_t((next*36+e)*8+2*low+t)*block;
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
                                auto dest=&sum[block*(2*k+t)+pair_id(x,y)*m];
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
                    for(int h=low;h<8;h+=4){
                        auto out=g+size_t((a*36+u)*8+h)*block;
                        Long left=weights[2*h],right=weights[2*h+1];
                        for(int j=0;j<block;j++){
                            T v;
                            if constexpr(pilot){
                                float l=float(left)/den,r=float(right)/den;
                                v=max(l*sum[j]+r*sum[3*block+j],r*sum[block+j]+l*sum[2*block+j])*0.04f;
                            }else{
                                Long num=max(left*sum[j]+right*sum[3*block+j],
                                             right*sum[block+j]+left*sum[2*block+j]);
                                v=Word((num+den-1)/den);
                            }
                            out[j]=b ? max(out[j],v) : v;
                        }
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
        if(upper>24812457)throw logic_error("upper");
    }
};
}

int main(int argc,char**argv){
    if(argc==2 && string(argv[1])=="--sample"){
        Fold<8> op;
        vector<Word> f(size_t(op.states)*op.block),g(f.size());
        for(size_t i=0;i<f.size();++i)f[i]=1+(i*1000033+4321)%scale;
        op.apply(f.data(),g.data());
        cout.write(reinterpret_cast<const char*>(g.data()),sizeof(Word)*g.size());
        return cout?0:1;
    }
    if(argc!=1)throw logic_error("use --sample or no arguments");
    Fold<96>().run(46);
}
