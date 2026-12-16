// Compare the packed integer operator with direct original-coordinate
// evaluation on a deterministic random table at eight rays per slot.
#define SELECTOR_SMALL_TEST
#include "check_adaptive.cpp"
#include <random>

namespace {
constexpr int m=Folded::m, volume=m*m*m;
int reflect(int i) { return (m-i)%m; }
struct State { int a,u,h,e,l; };
State complement(State q) { return {63-q.a,5-q.u,q.h,q.e,1-q.l}; }
int index(State q) { return (((q.a*6+q.u)*32+q.h)*2+q.e)*2+q.l; }

struct Comparison {
    Folded op;
    Folded::Table<Word> packed;
    vector<Word> full;
    mt19937_64 rng{7127641};

    void put(State q,int x,int y,int z,Word value) {
        auto& entry=full.at(index(q)*volume+(x*m+y)*m+z);
        if(entry && entry!=value) throw logic_error("conflicting entries");
        entry=value;
    }

    Comparison(): full(64*6*32*4*volume) {
        for(int a=0;a<32;++a) {
            auto& slab=packed[a];
            slab.resize(op.slab);
            for(auto& v:slab) v=1+rng()%scale;
            size_t n=0;
            for(int u=0;u<6;++u) for(int h=0;h<32;++h)
            for(int e:{0,1}) for(int l:{0,1})
            for(int y=0;y<m;++y) for(int x=0;x<=y;++x) for(int z=0;z<m;++z) {
                Word v=slab.at(n++);
                State q{a,u,h,e,l};
                put(q,x,reflect(y),z,v);
                put(q,y,reflect(x),z,v);
                put(complement(q),reflect(x),y,reflect(z),v);
                put(complement(q),reflect(y),x,reflect(z),v);
            }
            if(n!=op.slab) throw logic_error("input count");
        }
        if(find(full.begin(),full.end(),0)!=full.end()) throw logic_error("missing entry");
    }

    // Work in the original coordinates, with both halves of the state
    // space. Match the order of ceilings used in the integer comparison.
    Long direct(State q,int X,int Y,int Z) const {
        Long best=0;
        for(int b:{0,1}) {
            int bits=q.a+(b<<6), depart=0;
            for(int j=0;j<6;++j) depart=depart*2+(((bits>>j)^(bits>>(j+1)))&1);
            for(int choice:{0,1}) {
                Long value=0;
                for(int k:{0,1}) {
                    int delta=q.e^q.l^k;
                    Edge z=op.square[k][Z];
                    Long left=0,right=0;
                    for(int i:{0,1}) for(int j:{0,1}) {
                        int d=q.u-i+j+k;
                        if(d%2) continue;
                        State s{bits>>1,d/2+2*(bits&1),(2*q.h+delta)%32,
                                choice^(q.e*k),q.e^k};
                        auto base=full.data()+index(s)*volume;
                        Edge x=op.linear[i][X],y=op.linear[j][Y];
                        auto slice=[&](int zi) {
                            auto col=[&](int xi) {
                                return (y.u*base[(xi*m+y.l)*m+zi]+
                                        y.v*base[(xi*m+y.r)*m+zi]+Q-1)/Q;
                            };
                            return (x.u*col(x.l)+x.v*col(x.r)+Q-1)/Q;
                        };
                        left+=slice(z.l);
                        right+=slice(z.r);
                    }
                    value+=op.W[2*q.h+delta]*((z.u*left+z.v*right+Q-1)/Q);
                }
                best=max(best,(value+op.W[depart]-1)/op.W[depart]);
            }
        }
        return best;
    }

    // Evaluate one branch with common denominator Q^3, before any
    // intermediate rounding. The numerator is at most 81*scale*Q^3.
    using Wide=__uint128_t;
    Wide arc(State q,int X,int Y,int Z,int b,int choice,int i,int k) const {
        int j=(q.u+i+k)%2,delta=q.e^q.l^k;
        State s{(q.a+64*b)/2,(q.u-i+j+k)/2+2*(q.a&1),
                (2*q.h+delta)%32,choice^(q.e*k),q.e^k};
        Edge x=op.linear[i][X],y=op.linear[j][Y],z=op.square[k][Z];
        auto src=full.data()+index(s)*volume;
        Wide total=0;
        for(int a:{0,1}) for(int d:{0,1}) for(int t:{0,1}) {
            Word v=src[((a?x.r:x.l)*m+(d?y.r:y.l))*m+(t?z.r:z.l)];
            total+=Wide(a?x.v:x.u)*(d?y.v:y.u)*(t?z.v:z.u)*v;
        }
        return total;
    }

    void run() {
        vector<Word> g(op.slab);
        Long count=0,arcs=0;
        for(int a=0;a<32;++a) {
            fill(g.begin(),g.end(),UINT32_MAX);
            op.apply(packed,a,g);
            size_t n=0;
            for(int u=0;u<6;++u) for(int h=0;h<32;++h)
            for(int e:{0,1}) for(int l:{0,1}) {
                State q{a,u,h,e,l};
                for(int y=0;y<m;++y) for(int x=0;x<=y;++x) for(int z=0;z<m;++z) {
                    if(g.at(n++)!=direct(q,x,reflect(y),z)) throw logic_error("mismatch");
                    ++count;
                }
                int X=rng()%m,Y=rng()%m,Z=rng()%m;
                for(int b:{0,1}) for(int w:{0,1}) for(int i:{0,1}) for(int k:{0,1}) {
                    int j=(u+i+k)%2;
                    auto v=arc(q,X,Y,Z,b,w,i,k);
                    if(v!=arc(q,reflect(Y),reflect(X),Z,b,w,1-j,k) ||
                       v!=arc(complement(q),reflect(X),reflect(Y),reflect(Z),1-b,w^e,1-i,1-k))
                        throw logic_error("branch symmetry");
                    ++arcs;
                }
            }
            if(n!=op.slab) throw logic_error("output count");
        }
        cout<<count<<" packed entries and "<<arcs<<" branch symmetries passed"<<endl;
    }
};
}

int main() { Comparison().run(); }
