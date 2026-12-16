// Check two inputs of the suffix test by ungrouped transitions.
// Outputs the coefficient matrix for one direction, in 2^-58 units.
#define SELECTOR_CYCLE
#define main signed_main
#include "check_signed_difference.cpp"
#undef main

int main(int argc,char** argv){
    require(argc==2 || (argc==3 && string(argv[2])=="--next"));
    bool next=argc==3;
    load(argv[1]);
    cycleCap=next?24817127:24817170;
    cycleDen=25000000;
    int P=next?768:3000,R=next?0:5670;
    // Starting carry zero. At step 12 the old marker is the current bit.
    using State=std::array<Level,3>;
    State child,now;
    for(int s=0;s<3;s++){
        child[s].swap(h[s]);
        now[s].resize(pairs);
    }
    static bool need[13][3][pairs];
    need[0][1][R]=true;
    for(int d=0;d<12;d++){
        for(int s=-1;s<=1;s++)for(int r=0;r<pairs;r++)if(need[d][s+1][r]){
            for(int k:{0,1})for(int i:{0,1})for(int j:{0,1}){
                int a=s+1+k-((P>>d)&1)-i-j;
                if(a%2)continue;
                require(a>=-2 && a<=2);
                for(auto e:rule[r].edges[i][j])if(e.weight)
                    need[d+1][a/2+1][e.to]=true;
            }
        }
    }
    int checked=0;
    for(int d=12;d>=0;d--){
        for(int s=-1;s<=1;s++)for(int r=0;r<pairs;r++)if(need[d][s+1][r]){
            Form b[2];
            for(int k:{0,1}){
                const Level* c[2]={};
                for(int i:{0,1})for(int j:{0,1}){
                    int a=s+1+k-((P>>d)&1)-i-j;
                    if(a%2)continue;
                    require(a>=-2 && a<=2);
                    c[i]=&child[a/2+1];
                }
                branch(b[k],c,r,(s+1+k-((P>>d)&1)+4)%2,k);
            }
            Form& z=now[s+1][r];
            for(auto m:{&Form::a,&Form::b,&Form::c})
                combine(z.*m,b[0].*m,b[1].*m,d==12?&(child[s+1][r].*m):nullptr);
            ++checked;
        }
        child.swap(now);
    }
    require(checked==(next?121778:82642));
    cerr<<checked<<" ungrouped rows"<<endl;
    // At delay 21 use (1,-1) instead of the first axis.
    const Form& f=child[1][R];
    for(int i=0;i<n;i++){
        for(int j=0;j<n;j++){
            I t=f.a.a[i][j];
            if(next)t+=f.c.a[i][j]-2*f.b.a[i][j];
            cout<<t<<" ";
        }
        cout<<"\n";
    }
}
