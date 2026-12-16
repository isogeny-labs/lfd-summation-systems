// All actual integer stencils on the endpoint mesh, using square arc coordinates.
#define SELECTOR_CONSTANT
#include "check_linked_quadratic.cpp"

namespace {
void require(bool ok){if(!ok) throw logic_error("independent endpoint stencil");}

int length(int x,int y){
    I m=I(10000)*(x*x+y*y)-I(8769)*x*y;
    int r=0;
    for(int s=1<<16;s;s>>=1)if(I(r+s)*(r+s)<=m)r+=s;
    return r;
}

struct Line { int a,b; I u,v; };
Line check_line(const Transfer& op,int digit,int i,bool flip){
    const auto& ticks=op.ticks;
    auto point=[&](int k){
        int t=ticks[k];
        return pair<int,int>{min(360,1080-t),min(360,t-360)};
    };
    auto [x,y]=point(i);
    int h=length(x,y);
    if(digit)x=y-2*x;
    else y=x-2*y;
    if(x+y<0 || (x+y==0 && x<0))x=-x,y=-y;
    I r=max(x,y),t=360*(x<y ? 3*r-x : r+y);
    int a=int(upper_bound(ticks.begin(),ticks.end(),int(t/r))-ticks.begin())-1;
    require(0<=a && a<op.m);
    int b=a+1;
    auto [u,v]=point(a);
    auto [s,w]=point(b);
    I d=ticks[b]-ticks[a],right=t-r*ticks[a],left=r*d-right;
    require(360*d*x==left*u+right*s && 360*d*y==left*v+right*w);
    I denom=360*d*h;
    auto ceiling=[&](I mass,int l){
        __int128 n=__int128(mass)*l*Q;
        return I((n+denom-1)/denom);
    };
    auto index=[&](int j){return flip?(op.m-j)%op.m:j%op.m;};
    return {index(a),index(b),ceiling(left,length(u,v)),ceiling(right,length(s,w))};
}
}

void check_grid(const Transfer& op,I expected){
    vector<vector<int>> ix(op.m,vector<int>(op.m));
    int r=0;
    for(int y=0;y<op.m;y++)for(int x=0;x<=y;x++)ix[x][y]=ix[y][x]=r++;
    vector<Entry> synthetic;
    uint32_t seed=713;
    auto pick=[&](){seed=1664525U*seed+1013904223U;return int32_t(seed%80000001U)-40000000;};
    for(int i=0;i<op.pairs;i++)synthetic.push_back(Entry{pick(),pick(),pick()});
    I count=0;
    for(int flip:{0,1})for(int i:{0,1})for(int j:{0,1}){
        auto& map=op.maps[flip][i][j];
        for(int y=0;y<op.m;y++)for(int x=0;x<=y;x++){
            auto X=check_line(op,i,x,flip);
            auto Y=check_line(op,j^1,y,flip);
            auto& e=map[ix[x][y]];
            require(e.ll==ix[X.a][Y.a] && e.lr==ix[X.a][Y.b]);
            require(e.rl==ix[X.b][Y.a] && e.rr==ix[X.b][Y.b]);
            require(e.u==X.u && e.v==X.v && e.s==Y.u && e.t==Y.v);
            auto out=e(synthetic.data());
            auto component=[&](int32_t Entry::*field, bool diagonal){
                auto interpolate=[&](I l,I h,I a,I b){
                    I val=l*a+h*b;
                    I whole=abs(val)>>25;
                    return (val<0?-whole:whole)+2*I(diagonal);
                };
                auto Yval=[&](int k){
                    return interpolate(Y.u,Y.v,synthetic[ix[k][Y.a]].*field,synthetic[ix[k][Y.b]].*field);
                };
                return interpolate(X.u,X.v,Yval(X.a),Yval(X.b));
            };
            require(out.a==component(&Entry::a,true) && out.b==component(&Entry::b,false)
                     && out.c==component(&Entry::c,true));
            ++count;
        }
    }
    require(count==expected);
    cout<<count<<" stencils and signed blends checked"<<endl;
}

int main(){
    check_grid(Transfer(endpoint_grid()),332928);
    check_grid(Transfer(delay15_grid()),173888);
}
