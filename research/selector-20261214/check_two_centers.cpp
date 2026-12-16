// Fixed integer centers in the two remaining sequences.
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"

namespace {
struct Cap { int num,den; };

template<class T>
void step(const Transfer& op,int p,const vector<T>& f,vector<Real>* trial,Cap cap) {
    constexpr bool pilot=is_same_v<T,Real>;
    using V=conditional_t<pilot,Real,Wide>;
    int states=(p+1)/2;
    if(f.size()!=size_t(states)*op.pairs) throw logic_error("size");
    I failures=0;
    #pragma omp parallel for reduction(+:failures)
    for(int t=0;t<states;++t) {
        const T* src[2][2];
        const Stencil* st[2][2];
        bool flip[2][2];
        for(int k:{0,1}) for(int i:{0,1}) {
            int j=(t+i+k)%2,v=(t-i+j+p*k)/2;
            bool b=v>=states;
            flip[k][i]=b;
            if(b) v=p-v;
            if(v<0 || v>=states) throw logic_error("child");
            src[k][i]=f.data()+size_t(v)*op.pairs;
            st[k][i]=op.maps[b][i][j].data();
        }
        for(int r=0;r<op.pairs;++r) {
            V sum{};
            for(int k:{0,1}) {
                V pair{};
                for(int i:{0,1}) {
                    V v=st[k][i][r](src[k][i]);
                    if(flip[k][i]) swap(v.a,v.c);
                    pair=pair+v;
                }
                sum=sum+pair.push(k);
            }
            size_t id=size_t(t)*op.pairs+r;
            if constexpr(pilot) {
                (*trial)[id]=sum*0.04f;
            } else {
                auto v=f[id];
                Wide diff=Wide{v.a,v.b,v.c}*cap.num+sum*(-cap.den);
                if(!positive(diff)) ++failures;
            }
        }
    }
    if(failures) throw logic_error("fixed-center upper bound");
}

void check(const Transfer& op,int p,Cap cap,int steps=52) {
    vector<Real> f(size_t((p+1)/2)*op.pairs,Real{1,-0.4384471872f,1});
    {
        vector<Real> g(f.size());
        for(int it=1;it<=steps;++it) {
            step(op,p,f,&g,cap);
            if(it%8==0 || it==steps) {
                double peak=0;
                for(size_t i=0;i<f.size();i+=127) {
                    double x=f[i].a,y=f[i].b,z=f[i].c;
                    double a=g[i].a,b=g[i].b,c=g[i].c;
                    double d=x*z-y*y,t=(a*z+c*x-2*b*y)/d;
                    double e=(a*c-b*b)/d;
                    peak=max(peak,12.5*(t+sqrt(max(0.,t*t-4*e))));
                }
                cout<<p<<" trial "<<it<<" sampled "<<fixed<<peak<<endl;
            }
            f.swap(g);
        }
    }
    double top=0;
    for(auto t:f) top=max(top,double(max(t.a,t.c)));
    auto integer=[&](double a) {
        double v=a*unit/top;
        if(!(abs(v)<=unit)) throw logic_error("range");
        return int32_t(v);
    };
    vector<Entry> h(f.size());
    for(size_t i=0;i<f.size();++i) {
        Entry v{integer(f[i].a),integer(f[i].b),integer(f[i].c)};
        if(!positive({v.a,v.b,v.c})) throw logic_error("positivity");
        h[i]=v;
    }
    vector<Real>().swap(f);
    step(op,p,h,nullptr,cap);
    cout<<p<<" passed "<<h.size()<<" comparisons at "<<cap.num<<"/"<<cap.den<<endl;
}
}

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--delay13") {
        Transfer op(endpoint_grid());
        for(int p:{8191,8193}) check(op,p,{248150,10000},64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--delay14") {
        Transfer op(endpoint_grid());
        for(int p:{16383,16385}) check(op,p,{2481525,100000},72);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--delay11") {
        Transfer op(endpoint_grid());
        for(int p:{2047,2049}) check(op,p,{2481512,100000},64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--outer129") {
        Transfer op(outer_endpoint_grid());
        for(int c:{14,15,16})for(int sign:{-1,1})
            check(op,(1<<c)+sign,{248161,10000},c==16?72:64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--compare129") {
        Transfer op(endpoint_grid());
        for(int c:{9,11,12,13})for(int sign:{-1,1})
            check(op,(1<<c)+sign,{124079,5000},56);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--delay18") {
        Transfer op(center_grid(96));
        for(int sign:{-1,1}) check(op,(1<<18)+sign,{248169,10000},68);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--late18") {
        Transfer op(center_grid(96));
        for(int c=14;c<=17;++c)
            for(int sign:{-1,1}) check(op,(1<<c)+sign,{248169,10000},c==17 ? 60 : 52);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--early18") {
        Transfer op(center_grid(128));
        for(int c:{9,11,12,13})
            for(int sign:{-1,1}) check(op,(1<<c)+sign,{248169,10000});
        check(Transfer(center_grid(240)),1023,{248169,10000});
        check(Transfer(center_grid(288)),1025,{248169,10000});
        return 0;
    }
    if(argc==2 && string(argv[1])=="--fourteenth") {
        Transfer op(nodes(96,false)[0]);
        for(int sign:{-1,1}) check(op,(1<<15)+sign,{248212,10000});
        return 0;
    }
    if(argc==2 && string(argv[1])=="--longer") {
        Transfer op(nodes(64,false)[0]);
        for(int c=18;c<=19;++c)
            for(int sign:{-1,1}) check(op,(1<<c)+sign,{248225,10000});
        return 0;
    }
    if(argc==2 && string(argv[1])=="--next") {
        Transfer op(nodes(96,false)[0]);
        for(int c=15;c<=17;++c)
            for(int sign:{-1,1}) check(op,(1<<c)+sign,{248225,10000});
        return 0;
    }
    if(argc==2 && string(argv[1])=="--further") {
        Transfer op(nodes(96,false)[0]);
        for(int c=12;c<=14;++c)
            for(int sign:{-1,1}) check(op,(1<<c)+sign,{248212,10000});
        return 0;
    }
    if(argc==2 && string(argv[1])=="--center13") {
        Transfer op(nodes(96,false)[0]);
        check(op,13,{248212,10000});
        return 0;
    }
    if(argc==2 && string(argv[1])=="--thirteenth") {
        Transfer op(nodes(96,false)[0]);
        for(int c=7;c<=11;++c)
            for(int sign:{-1,1}) check(op,(1<<c)+sign,{248212,10000});
        return 0;
    }
    bool next=argc==2 && string(argv[1])=="--eleventh";
    if(argc!=1 && !next) throw logic_error("use no arguments, --eleventh, --thirteenth, --center13, --further, --next, --longer, --fourteenth, --early18, --late18, --delay18, --compare129, --delay11 or --outer129");
    Transfer op(nodes(64,false)[0]);
    Cap cap=next ? Cap{24828,1000} : Cap{248301,10000};
    for(int c=next ? 7 : 12;c<=(next ? 11 : 16);++c)
        for(int sign:{-1,1}) check(op,(1<<c)+sign,cap);
}
