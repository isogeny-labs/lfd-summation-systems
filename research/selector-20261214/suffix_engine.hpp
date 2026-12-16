// Include once after check_signed_difference.cpp with SELECTOR_CYCLE.
namespace {
// Keep separate caches at the two endpoints. At each layer the two
// possible child indices are consecutive, hence have distinct residues.
struct Slot{Level level;int tag=99;};
struct Engine{
    Slot slots[13][3];
    const Level& eval(int d,int x){
        if(d<0)return h[x+1];
        Slot& slot=slots[d][(1-x)%3];
        if(slot.tag==x)return slot.level;
        const Level* child[2][2];
        for(int k:{0,1})for(int i:{0,1}){
            int a=x+1+k-i;
            child[k][i]=&eval(d-1,(a-(a&1))/2);
        }
        if(d>0)for(int k:{0,1})for(int i:{0,1}){
            int a=x+1+k-i,y=(a-(a&1))/2;
            require(slots[d-1][(1-y)%3].tag==y);
        }
        auto& out=slot.level;
        out.resize(pairs);
#ifdef RETUNED_208
        #pragma omp parallel for schedule(static)
#endif
        for(int r=0;r<pairs;r++){
            Form p,q;
            branch(p,child[0],r,(x+1)&1,0);
            branch(q,child[1],r,x&1,1);
            auto t=d?nullptr:&h[x+1][r];
            combine(out[r].a,p.a,q.a,t?&t->a:nullptr);
            combine(out[r].b,p.b,q.b,t?&t->b:nullptr);
            combine(out[r].c,p.c,q.c,t?&t->c:nullptr);
        }
        slot.tag=x;
        return out;
    }
} eng[2];
}
