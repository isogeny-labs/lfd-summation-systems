// Strengthened ordinary and delayed comparisons for the next three ranks.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--ordinary") {
        for(int p:{49,59,61,47,81}) {
            int m=(p==47 || p==81) ? 256 : 128;
            cout<<p<<" mod "<<m<<flush;
            check(Ordinary(64,m,p),48,24810000);
        }
        for(int p:{239,193}) {
            cout<<p<<" mod 512"<<flush;
            check(Ordinary(48,512,p),48,24810000);
        }
        return 0;
    }
    if(argc==2 && string(argv[1])=="--late63") {
        check(Delayed(63,1,8,{10000000,9900000},64),44,24816600);
        return 0;
    }
    if(argc!=1) throw logic_error("use no arguments, --ordinary or --late63");
    check(Delayed(17,1,8,{10000000,9900000},64),44,24815834);
}
