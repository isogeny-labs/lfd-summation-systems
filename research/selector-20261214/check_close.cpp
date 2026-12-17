// Exact column comparisons. See eighth_slope.md and tenth_slope.md.
#include <algorithm>
#include <array>
#include <cmath>
#include <cstdint>
#include <iostream>
#include <iterator>
#include <numeric>
#include <set>
#include <string>
#include <stdexcept>
#include <utility>
#include <vector>
#include "center_knots.hpp"

using Int=std::int64_t;

struct Form {
    Int a,b,c; // a x^2 + 2 b x y + c y^2
    Form operator+(Form z) const {return {a+z.a,b+z.b,c+z.c};}
    Form operator-(Form z) const {return {a-z.a,b-z.b,c-z.c};}
    Form operator*(Int k) const {return {a*k,b*k,c*k};}
    Form push(int k) const {
        return k ? Form{4*a,-2*(a+b),a+2*b+c} : Form{a+2*b+c,-2*(b+c),4*c};
    }
    bool positive() const {return a>0 && __int128(a)*c>__int128(b)*b;}
};

struct Edge {int l,r; Int u,v;};

using namespace std;
constexpr int m=768;


vector<int> grid() {
    // Positive half of the grid, from the seam through the diagonal.
    vector<int> t={
        0,4,8,12,16,18,20,24,28,32,36,40,44,48,52,56,60,64,
        68,72,76,80,84,88,96,104,112,120,124,128,132,136,144,152,160,168,
        176,184,192,200,208,216,224,228,232,236,240,244,248,252,256,260,264,268,
        272,276,280,284,288,292,296,300,304,308,312,316,320,324,328,336,340,344,
        348,352,356,360,364,368,372,376,380,384,388,392,396,400,404,408,412,416,
        420,424,428,432,436,440,444,448,452,456,460,464,468,472,476,480,484,488,
        492,496,500,504,508,512,516,520,524,528,532,536,540,544,548,552,556,560,
        564,568,572,576,580,584,588,592,596,600,604,608,612,616,620,624,628,632,
        636,640,644,648,652,656,660,664,668,672,676,680,684,688,692,696,700,704,
        708,712,716,720,724,728,730,732,734,736,738,740,742,744,746,748,750,752,
        754,756,758,760,762,764,766,767,768,769,770,772,774,776,778,780,782,784,
        786,788,790,792,794,796,798,800,802,804,806,808,810,812,814,816,818,820,
        822,824,826,828,830,832,834,836,838,840,842,844,846,848,850,852,854,856,
        858,860,862,864,866,868,870,872,874,876,878,880,882,884,886,888,890,892,
        894,896,898,900,902,904,906,908,910,912,914,916,918,920,922,924,926,928,
        930,932,934,936,938,940,942,944,946,948,950,952,954,956,958,959,960,961,
        962,964,966,968,970,972,974,976,978,980,982,984,986,988,990,992,994,996,
        998,1000,1002,1004,1005,1006,1007,1008,1009,1010,1011,1012,1013,1014,1015,1016,1017,1018,
        1019,1020,1021,1022,1023,1024,1025,1026,1027,1028,1029,1030,1031,1032,1033,1034,1035,1036,
        1038,1040,1042,1044,1046,1048,1050,1052,1053,1054,1055,1056,1057,1058,1060,1062,1064,1066,
        1068,1070,1072,1074,1076,1078,1080,1082,1084,1086,1088,1090,1092,1094,1096,1098,1100,1102,
        1104,1106,1108,1110,1112,1114,1116,1118,1120,1122,1124,1126,1128,1130,1132,1134,1136,1138,
        1140,1142,1144,1146,1148,1150,1151,1152,1153,1154,1156,1158,1160,1162,1164,1166,1168,1170,
        1172,1174,1176,1178,1180,1182,1184,1186,1188,1190,1192,1194,1196,1198,1200,1202,1204,1206,
        1208,1210,1212,1214,1216,1218,1220,1222,1224,1228,1232,1236,1240,1244,1248,1252,1256,1260,
        1264,1268,1272,1276,1280,1284,1288,1292,1296,1300,1304,1308,1312,1316,1320,1324,1328,1332,
        1336,1340,1342,1344,1346,1348,1352,1356,1360,1364,1368,1372,1376,1380,1382,1384,1388,1392,
        1396,1400,1404,1408,1412,1416,1420,1424,1428,1432,1436,1440,1444,1448,1452,1456,1460,1464,
        1466,1468,1470,1472,1474,1476,1480,1484,1488,1492,1496,1498,1500,1502,1504,1508,1510,1512,
        1514,1516,1518,1520,1522,1524,1526,1528,1530,1532,1534,1536};
    for(int j=int(t.size())-2;j>0;--j) t.push_back(4*m-t[j]);
    if(t.front()!=0 || t[t.size()/2]!=2*m) throw logic_error("grid");
    for(int i=0;i<int(t.size());++i) {
        int d=(i+1<int(t.size()) ? t[i+1] : 4*m)-t[i];
        if(d<=0 || m%d || t[i]%d) throw logic_error("alignment");
    }
    return t;
}

template<int p,int radius=768,bool split=false,Int scale=100000000,int changes=0>
struct Probe {
    static_assert(scale>0 && scale<=5000000000LL);
    static_assert(radius>0 && (radius<=768 || (radius==1260 && p==129 && scale==2000000000LL)));
    static constexpr int m=radius;
    static_assert(changes==0 || changes==6 || changes==8);
    static constexpr bool restricted=changes!=0;
    static_assert(restricted ? p==1 : p==7 || p==43 || p==63 || p==65 || p==9 || p==85 || p==31 || p==33 || p==127 || p==129 || p==13 || p==255 || p==257);
    static constexpr int half=restricted ? (1<<changes) : (p+1)/2;
    static vector<int> directions() {
        if(m==1260) {
            auto a=center129::half;
            for(int i=int(a.size())-2;i>=1;i--)a.push_back(4*m-a[i]);
            return a;
        }
        if(m==768) return grid();
        vector<int> ticks(static_cast<size_t>(4)*m);
        iota(ticks.begin(),ticks.end(),0);
        return ticks;
    }
    static vector<int> refined_grid() {
        auto ticks=directions();
        vector<int> g;
        for(int i=0;i<int(ticks.size());i++) {
            int x=ticks[i],y=i+1<int(ticks.size()) ? ticks[i+1] : 4*m;
            g.push_back(x);
            if(y-x>1) {
                if((y-x)%2) throw logic_error("odd interval");
                g.push_back((x+y)/2);
            }
        }
        return g;
    }
    vector<int> t=split ? refined_grid() : directions();
    int n=int(t.size()), pairs=n*(n+1)/2;
    vector<array<Edge,3>> rows;
    vector<Form> f;

    Edge edge(int x,int y,int bound) const {
        if (x+y<0 || (x+y==0 && x<0)) { x=-x; y=-y; }
        int r=max(x,y);
        if(r<=0 || r>bound*m) throw logic_error("edge radius");
        int h=(x<y ? 3*r-x : r+y)*m;
        int l=int(upper_bound(t.begin(),t.end(),h/r)-t.begin())-1;
        if(l<0 || l>=n) throw logic_error("sector");
        int d=(l+1<n ? t[l+1] : 4*m)-t[l], v=(h-r*t[l])/d;
        if(v<0 || v>=r || r*t[l]+v*d!=h) throw logic_error("weight");
        return {l,(l+1)%n,r-v,v};
    }
    Probe(): f(static_cast<size_t>(half)*pairs,Form{scale,0,scale}) {
        set<pair<int,int>> seen;
        auto add=[&](int x,int y) {
            if(x+y<0 || (x+y==0 && x<0)) { x=-x; y=-y; }
            int d=gcd(x,y);
            if(seen.emplace(x/d,y/d).second)
                rows.push_back({edge(x,x-2*y,4),edge(y-2*x,y,4),edge(x,y,2)});
        };
        for(int i:t) add(i<2*m ? m : 3*m-i,i<2*m ? i-m : m);
        if(int(rows.size())!=n) throw logic_error("mesh");
        for(int i:t) {
            int x=i<2*m ? m : 3*m-i,y=i<2*m ? i-m : m;
            add(2*x,x-y);
            add(y-x,2*y);
        }
    }
    static int index(int x,int y) {
        if(x>y) swap(x,y);
        return y*(y+1)/2+x;
    }
    // Coordinates are (X,JY,Z). The first two slots are interchangeable.
    Form eval(int c,Edge x,Edge y) const {
        bool flip=c>=half;
        if(flip) {
            c=2*half-1-c;
            x.l=x.l ? n-x.l : 0;
            x.r=x.r ? n-x.r : 0;
            y.l=y.l ? n-y.l : 0;
            y.r=y.r ? n-y.r : 0;
        }
        auto a=f.data()+c*pairs;
        Form z=(a[index(x.l,y.l)]*y.u + a[index(x.l,y.r)]*y.v)*x.u
              +(a[index(x.r,y.l)]*y.u + a[index(x.r,y.r)]*y.v)*x.v;
        return flip ? Form{z.c,z.b,z.a} : z;
    }
    // Restrict the linked operator to a=e=b=z=0. The internal
    // complement takes (u,h,l) to (1-u,h,1-l). Store u=0 only.
    Form restricted_step(int c,int x,int y) const {
        static constexpr Int w[]={
        10000000,9649456,9828623,9817709,9880936,9765731,9884589,9762122,
        9942317,9705440,9894279,9752561,9932064,9715459,9892508,9754307,
        9952542,9695469,9839178,9807177,9922845,9724485,9883363,9763332,
        9954471,9693590,9842922,9803447,9926086,9721310,9879573,9767078,
        9983364,9665536,9842603,9803765,9897163,9749719,9888638,9758124,
        9959389,9688803,9872748,9773830,9927307,9720115,9879635,9767017,
        9965750,9682619,9842298,9804068,9909677,9737407,9887544,9759204,
        9958235,9689926,9857385,9789063,9925223,9722155,9874733,9771865};
        // Independent copy of the eight-change certificate data. The
        // state checker verifies identity with the upper verifier.
        static constexpr Int eight[]={
        10000000,9644038,9822118,9818694,9874874,9766239,9877726,9763419,
        9933460,9708639,9893099,9748247,9930037,9711986,9893005,9748340,
        9946380,9696028,9832274,9808553,9925199,9716720,9876291,9764837,
        9947512,9694924,9833565,9807265,9926065,9715872,9874231,9766874,
        9968546,9674468,9846881,9794002,9897807,9743610,9888520,9752762,
        9958637,9684094,9862044,9778944,9921529,9720314,9872507,9768580,
        9965463,9677461,9844240,9796630,9901673,9739806,9888615,9752668,
        9957033,9685654,9857915,9783040,9921101,9720733,9869554,9771503,
        9977570,9665718,9821578,9819235,9893775,9747582,9879817,9761353,
        9939292,9702942,9874647,9766463,9932600,9709479,9880493,9760685,
        9963014,9679840,9832834,9807994,9903747,9737767,9873205,9767889,
        9946603,9695810,9847023,9793861,9919498,9722304,9879290,9761874,
        9976818,9666446,9822287,9818525,9895423,9745958,9880304,9760872,
        9944059,9698290,9869243,9771811,9930579,9711456,9878702,9762454,
        9964057,9678826,9833057,9807772,9903120,9738383,9874798,9766314,
        9947561,9694877,9852380,9788536,9919433,9722368,9878207,9762943,
        9991754,9651997,9826147,9814668,9882768,9758438,9882463,9758739,
        9938037,9704168,9884906,9756328,9930476,9711556,9885623,9755620,
        9951551,9690990,9834106,9806725,9917719,9724048,9876423,9764707,
        9948763,9693706,9837566,9803276,9921666,9720180,9873448,9767649,
        9978725,9664599,9837795,9803048,9893998,9747362,9884080,9757143,
        9950381,9692129,9869712,9771346,9922357,9719503,9876816,9764319,
        9964939,9677970,9838441,9802405,9903400,9738108,9885171,9756065,
        9950266,9692241,9854067,9786861,9923110,9718765,9872991,9768102,
        9985302,9658234,9825889,9814927,9886752,9754506,9882525,9758678,
        9940313,9701946,9878698,9762458,9929264,9712742,9881809,9759385,
        9956990,9685696,9832823,9808005,9910966,9730674,9876228,9764899,
        9949064,9693412,9843626,9797241,9920867,9720963,9875363,9765755,
        9979026,9664308,9830172,9810650,9893603,9747750,9880711,9760469,
        9944694,9697671,9871477,9769600,9926808,9715144,9879986,9761185,
        9961968,9680856,9833307,9807522,9903322,9738185,9878811,9762346,
        9947696,9694745,9851781,9789131,9922169,9719687,9874506,9766603};
        static_assert(size(w)==64 && size(eight)==256);
        constexpr const Int* weight=changes==8 ? eight : w;
        static_assert(weight[0]==10000000);
        Form sum{};
        for(int k:{0,1}) {
            // c=2h+l. With i=0 the child carry is k, with i=1 it is 0.
            int pattern=c^k, child=2*(pattern%(half/2))+k;
            int first=k ? 2*half-1-(child^1) : child;
            Form v=eval(first,rows[x][0],rows[y][1-k])
                  +eval(child,rows[x][1],rows[y][k]);
            Form z=v.push(k);
            // Subtract 2I for the entrywise signed truncation error.
            auto weighted=[&](Int t){return Int(__int128(t)*weight[pattern]/weight[0]);};
            sum=sum+Form{weighted(z.a)-2,weighted(z.b),weighted(z.c)-2};
        }
        return sum;
    }
    // For i=0 the second digit is j, for i=1 it is 1-j.
    // The J in the second coordinate exchanges these digits.
    Form step(int c,int x,int y) const {
        if constexpr(restricted) return restricted_step(c,x,y);
        Form sum{};
        for(int k:{0,1}) {
            int j=(c+k)%2;
            Form q=eval((c+j+p*k)/2,rows[x][0],rows[y][1-j])
                  +eval((c-j+p*k)/2,rows[x][1],rows[y][j]);
            sum=sum+q.push(k);
        }
        return sum;
    }
    void prolong(const vector<Form>& input) {
        auto ticks=directions();
        int a=ticks.size(),stride=a*(a+1)/2;
        if(input.size()!=size_t(stride)*half) throw logic_error("coarse size");
        vector<Edge> es;
        for(int t0:t) {
            int i=upper_bound(ticks.begin(),ticks.end(),t0)-ticks.begin()-1;
            int r=ticks[i]<t0;
            es.push_back({i,(i+1)%a,2-r,r});
        }
        #pragma omp parallel for
        for(int c=0;c<half;++c)for(int y=0;y<n;++y)for(int x=0;x<=y;++x){
            Edge X=es[x],Y=es[y];
            auto b=&input[static_cast<size_t>(c)*stride];
            Form v=(b[index(X.l,Y.l)]*Y.u+b[index(X.l,Y.r)]*Y.v)*X.u+
                   (b[index(X.r,Y.l)]*Y.u+b[index(X.r,Y.r)]*Y.v)*X.v;
            f[c*pairs+index(x,y)]={v.a/4,v.b/4,v.c/4};
        }
    }
    // Estimate how much interpolation of Bf overstates Bf on each
    // refined cell. Charge a positive part of the residual matrix
    // to every incident vertex. This only generates a candidate.
    void losses(vector<Form>& loss) const {
        #pragma omp parallel for schedule(dynamic)
        for(int c=0;c<half;++c) {
            vector<Form> g(pairs);
            for(int y=0;y<n;++y) for(int x=0;x<=y;++x) {
                Form q=step(c,x,y);
                g[index(x,y)]={q.a/(m*m),q.b/(m*m),q.c/(m*m)};
            }
            int r=int(rows.size());
            for(int y=n;y<r;++y) for(int x=0;x<=y;++x) {
                Edge X=rows[x][2],Y=rows[y][2];
                auto blend=[&](int i){return g[index(i,Y.l)]*Y.u+g[index(i,Y.r)]*Y.v;};
                Form e=blend(X.l)*X.u+blend(X.r)*X.v-step(c,x,y);
                Int den=(X.u+X.v)*(Y.u+Y.v);
                auto mark=[&](int i,int j){
                    Form& l=loss[c*pairs+index(i,j)];
                    Form z=e-l*den;
                    if(z.a<=0 && z.c<=0 && __int128(z.a)*z.c>=__int128(z.b)*z.b) return;
                    double a=double(z.a)/den,b=double(z.b)/den,d=double(z.c)/den;
                    double mid=(a+d)*0.5,h=(a-d)*0.5,rad=sqrt(h*h+b*b);
                    if(mid<rad) {
                        double t=(mid+rad)/(2*rad);
                        a=t*(rad+h);
                        b=t*b;
                        d=t*(rad-h);
                    }
                    l=l+Form{llround(a)+1,llround(b),llround(d)+1};
                    if(max({abs(l.a),abs(l.b),abs(l.c)})>scale)
                        throw logic_error("loss");
                };
                mark(X.l,Y.l);
                if(Y.v) mark(X.l,Y.r);
                if(X.v) mark(X.r,Y.l);
                if(X.v && Y.v) mark(X.r,Y.r);
            }
        }
    }
    void trial(int steps=48,bool adjust=false) {
        vector<Form> loss;
        if(adjust) {
            loss.resize(f.size());
            losses(loss);
        }
        vector<Form> g(f.size());
        for(int it=0;it<steps;++it) {
            Int top=0;
            #pragma omp parallel for reduction(max:top) schedule(dynamic)
            for(int c=0;c<half;++c) for(int y=0;y<n;++y) for(int x=0;x<=y;++x) {
                auto v=step(c,x,y);
                if(adjust) v=v-loss[c*pairs+index(x,y)]*(m*m);
                g[c*pairs+index(x,y)]=v;
                top=max({top,v.a,v.b,v.c,-v.a,-v.b,-v.c});
            }
            if(top<=0) throw logic_error("trial");
            auto rescale=[=](Int v){return Int(__int128(v)*scale/top);};
            #pragma omp parallel for
            for(int i=0;i<int(g.size());++i) {
                auto v=g[i];
                f[i]={rescale(v.a),rescale(v.b),rescale(v.c)};
            }
            if(it%12==11) cout<<"trial "<<it+1<<" ratio "<<fixed<<double(top)/scale/m/m<<endl;
        }
    }
    void correct(int pilot_num,int pilot_den,int sweeps) {
        static_assert(scale<=100000000);
        if(pilot_num<=0 || pilot_num>6383 || pilot_den<=0 || pilot_den>257)
            throw logic_error("correction parameters");
        // Seek slack by using a slightly higher threshold for the pilot.
        // No assumption about convergence is needed for verify().
        constexpr Int unit=100000000;
        int r=int(rows.size());
        for(int sweep=0;sweep<sweeps;++sweep) {
            vector<Int> cuts(f.size());
            Int failures=0,peak=0;
            #pragma omp parallel for reduction(+:failures) reduction(max:peak) schedule(dynamic)
            for(int c=0;c<half;++c) for(int y=0;y<r;++y) for(int x=0;x<=y;++x) {
                Edge X=rows[x][2],Y=rows[y][2];
                Form base=eval(c,X,Y)*pilot_num,diff=step(c,x,y)*pilot_den-base;
                if(diff.positive()) continue;
                ++failures;
                Int lo=0,hi=unit/2;
                while(hi-lo>1) {
                    Int j=(lo+hi)/2;
                    auto gain=[=](Int v){return Int(__int128(v)*j/unit);};
                    Form z{gain(base.a),gain(base.b),gain(base.c)};
                    if((diff+z).positive()) hi=j;
                    else lo=j;
                }
                peak=max(peak,hi);
                auto mark=[&](int i,int j) {
                    auto& a=cuts[c*pairs+index(i,j)];
                    a=max(a,hi+3);
                };
                mark(X.l,Y.l);
                if(Y.v) mark(X.l,Y.r);
                if(X.v) mark(X.r,Y.l);
                if(X.v && Y.v) mark(X.r,Y.r);
            }
            cout<<"sweep "<<sweep<<" failures "<<failures<<" peak "<<peak<<endl;
            if(!failures) break;
            #pragma omp parallel for
            for(int i=0;i<int(f.size());++i) if(cuts[i]) {
                Form z=f[i]*(unit-cuts[i]);
                f[i]={z.a/unit,z.b/unit,z.c/unit};
            }
        }
    }
    // Form num*f - den*Bf in 128 bits. A sign change then gives
    // the lower comparison. Require 64-bit entries for determinants.
    Form difference(int c,int x,int y,int num,int den) const {
        Form child=step(c,x,y), parent=eval(c,rows[x][2],rows[y][2]);
        auto diff=[&](Int u,Int v) {
            __int128 a=__int128(v)*num-__int128(u)*den;
            if(a<=-(__int128(1)<<63)||a>=(__int128(1)<<63)) throw logic_error("diff");
            return Int(a);
        };
        return {diff(child.a,parent.a),diff(child.b,parent.b),diff(child.c,parent.c)};
    }
    // Reduce vertices incident to a failed lower comparison.
    void polish(int num,int den,int sweeps) {
        if(num!=22991 || den!=926) throw logic_error("cut parameters");
        int r=int(rows.size());
        for(int iter=0;iter<sweeps;++iter) {
            vector<Form> cuts(f.size());
            Int missed=0;
            #pragma omp parallel for schedule(dynamic) reduction(+:missed)
            for(int c=0;c<half;++c) for(int y=0;y<r;++y) for(int x=0;x<=y;++x) {
                Edge X=rows[x][2],Y=rows[y][2];
                Form e=difference(c,x,y,num,den);
                if((e*(-1)).positive()) continue;
                ++missed;
                Int k=Int(num)*(X.u+X.v)*(Y.u+Y.v);
                auto mark=[&](int i,int j) {
                    Form& l=cuts[c*pairs+index(i,j)];
                    double a=double(e.a)/k-l.a,b=double(e.b)/k-l.b,d=double(e.c)/k-l.c;
                    double mid=(a+d)*0.5,h=(a-d)*0.5,rad=sqrt(h*h+b*b);
                    if(mid+rad<=-2) return;
                    if(mid<rad && rad>0) {
                        double t=max(0.,mid+rad)/(2*rad);
                        a=t*(rad+h);
                        b=t*b;
                        d=t*(rad-h);
                    }
                    l=l+Form{llround(a)+4,llround(b),llround(d)+4};
                    if(max({abs(l.a),abs(l.b),abs(l.c)})>scale)
                        throw logic_error("cut");
                };
                mark(X.l,Y.l);
                if(Y.v) mark(X.l,Y.r);
                if(X.v) mark(X.r,Y.l);
                if(X.v && Y.v) mark(X.r,Y.r);
            }
            cout<<"polish "<<iter<<" missed "<<missed<<endl;
            if(!missed) break;
            for(int i=0;i<int(f.size());++i) {
                Form z=f[i]-cuts[i];
                if(max({abs(z.a),abs(z.b),abs(z.c)})>scale)
                    throw logic_error("cut result");
                f[i]=z;
            }
        }
    }
    void verify(bool lower,int num,int den) const {
        if constexpr(restricted) {
            if(!lower) throw logic_error("restricted step rounds down");
        }
        if(num<=0 || num>248283 || den<=0 || den>10000) throw logic_error("comparison parameters");
        for(Form z:f)
            if(!z.positive() || max({z.a,z.b,-z.b,z.c})>scale) throw logic_error("candidate");
        int r=int(rows.size());
        Int good=0;
        #pragma omp parallel for reduction(+:good) schedule(dynamic)
        for(int c=0;c<half;++c) for(int y=0;y<r;++y) for(int x=0;x<=y;++x) {
            Form z=difference(c,x,y,num,den);
            if((lower ? z*(-1) : z).positive()) ++good;
        }
        if(good!=1LL*half*r*(r+1)/2) throw logic_error("comparison");
        if constexpr(restricted) cout<<"Restricted linked rate > ";
        else cout<<"R("<<p<<(lower ? ") > " : ") < ");
        cout<<num<<"/"<<den<<", "<<n<<" rays, "<<r<<" refined, "<<good<<" checks"<<endl;
    }
};


// The adaptive mesh is used by default. The wider comparisons can
// use a uniform square of smaller radius.
template<int p,int radius=768>
void bounds(int steps,int hi,int hi_den,int pilot,int pilot_den,int sweeps,int lo,int lo_den) {
    Probe<p,radius> op;
    op.trial(steps);
    op.verify(false,hi,hi_den);
    if(sweeps) op.correct(pilot,pilot_den,sweeps);
    op.verify(true,lo,lo_den);
}

template<int p,bool twelfth=false> void sharpen() {
    Probe<p> coarse;
    coarse.trial(60);
    Probe<p,768,true> fine;
    fine.prolong(coarse.f);
    vector<Form>().swap(coarse.f);
    fine.trial(28);
    Probe<p,768,true,5000000000LL> precise;
    precise.f.swap(fine.f);
    vector<Form>().swap(fine.f);
    for(auto& z:precise.f) z=z*50;
    if constexpr(twelfth) {
        static_assert(p==63);
        precise.trial(24,true);
        precise.verify(true,15170,611);
        precise.verify(true,15468,623);
    } else if constexpr(p==63) {
        precise.trial(16);
        precise.verify(false,22991,926);
    } else {
        precise.trial(24,true);
        precise.polish(22991,926,6);
        precise.verify(true,22991,926);
    }
}

template<int p,int radius>
void center16(bool lower,int numerator,int denominator,int steps=60) {
    Probe<p,radius,false,5000000000LL> op;
    op.trial(steps);
    if(lower) {
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
    }
    op.verify(lower,numerator,denominator);
}

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--prediction13") {
        Probe<13,768,false,5000000000LL> op;
        op.trial(60);
        op.verify(false,248140,10000);
        op.trial(24,true);
        for(int i=0;i<6;i++) op.trial(2,true);
        op.verify(true,191377,7713);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--aligned129") {
        Probe<129,1260,false,2000000000LL> op;
        op.trial(72);
        op.verify(false,190614,7681);
        op.trial(28,true);
        for(int i=0;i<6;++i)op.trial(2,true);
        op.verify(true,190167,7663);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--bounds129") {
        Probe<129,384,false,5000000000LL> op;
        op.trial(64);
        op.verify(false,248164,10000);
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
        op.verify(true,119837,4829);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--lower127wide") {
        center16<127,448>(true,206006,8301,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--upper127fine") {
        center16<127,384>(false,248171,10000,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--lower255fine") {
        center16<255,288>(true,8910,359,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--lower127fine") {
        center16<127,320>(true,7321,295,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--lower127") {
        center16<127,224>(true,1762,71,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--order255") {
        center16<255,224>(false,9605,387,64);
        center16<257,256>(true,9605,387,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--sixteenth") {
        center16<13,48>(false,4963,200);
        center16<127,96>(false,9927,400);
        center16<129,160>(true,9703,391,52);
        center16<255,96>(true,9927,400);
        center16<257,96>(true,9927,400);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--fourteenth") {
        Probe<33,256,false,5000000000LL> op;
        op.trial(52);
        op.verify(false,695,28);
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
        op.verify(true,248212,10000);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--late31") {
        Probe<31,320,false,5000000000LL> op;
        op.trial(52);
        op.verify(false,31029,1250);
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
        op.verify(true,12188,491);
        op.verify(true,11493,463);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--order127") {
        {
            Probe<129,160,false,5000000000LL> upper;
            upper.trial(60);
            upper.verify(false,124083,5000);
        }
        Probe<127,160,false,5000000000LL> lower;
        lower.trial(60);
        lower.trial(24,true);
        for(int i=0;i<6;++i) lower.trial(2,true);
        lower.verify(true,124083,5000);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--counterexample") {
        Probe<33,128,false,5000000000LL> other;
        other.trial(52);
        other.verify(false,12411,500);
        Probe<31,192,false,5000000000LL> op;
        op.trial(52);
        op.verify(false,31029,1250);
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
        op.verify(true,3500,141);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--thirteenth") {
        Probe<85,160,false,5000000000LL> op;
        op.trial(52);
        op.verify(false,9929,400);
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
        op.verify(true,49643,2000);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--twelfth") {
        sharpen<63,true>();
        return 0;
    }
    if(argc==2 && string(argv[1])=="--exact-obstruction") {
        Probe<1,96,false,5000000000LL,8> op;
        op.trial(48);
        op.trial(20,true);
        for(int j=0;j<6;++j) op.trial(2,true);
        op.verify(true,31029,1250);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--obstruction") {
        Probe<1,96,false,100000000,6> op;
        op.trial(48);
        op.trial(20,true);
        for(int j=0;j<6;++j) op.trial(2,true);
        op.verify(true,2061,83);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--matrix") {
        Probe<9,132,false,5000000000LL> op;
        op.trial(52);
        op.trial(24,true);
        for(int i=0;i<6;++i) op.trial(2,true);
        op.verify(true,7474,301);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--sharpen") {
        sharpen<63>();
        sharpen<65>();
        return 0;
    }
    if(argc==2 && string(argv[1])=="--tenth") {
        bounds<9,132>(48,1912,77,1465,59,15,1316,53);
        bounds<85,96>(48,422,17,695,28,7,273,11);
        bounds<63>(60,8243,332,0,0,0,720,29);
        bounds<65>(60,3327,134,0,0,0,720,29);
        return 0;
    }
    if(argc!=1) throw logic_error("use no arguments, --tenth, --matrix, --obstruction, --exact-obstruction, --sharpen, --twelfth, --counterexample, --order127, --thirteenth, --late31, --fourteenth, --sixteenth, --order255, --lower127, --lower127fine, --lower127wide, --upper127fine, --lower255fine, --aligned129, --bounds129 or --prediction13");
    bounds<7>(48,2583,104,2583,104,12,1366,55);
    Probe<43> op;
    op.trial();
    op.correct(6383,257,12);
    op.verify(true,8966,361);
}
