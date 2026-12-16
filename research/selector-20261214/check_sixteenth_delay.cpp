// Strengthened ordinary and delayed comparisons for the next three ranks.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--rank22") {
        check(Ordinary(96,128,41),44,24812520);
        check(Ordinary(96,128,45),44,24802220);
        check(Ordinary(96,1024,171),44,24811772);
        return 0;
    }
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
    if(argc==2 && string(argv[1])=="--wide19") {
        check(Delayed(11,1,8,{10000000,9900000},128),44,24815030);
        check(Delayed(5,1,7,{10000000,9859449,9947682,9911304},128),46,24815046);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--split19") {
        // One extra bit at 96 rays did not give a sufficient cap.
        check(Ordinary(48,1024,501),48,24774361);
        check(Delayed(11,1,9,{10000000,9900000},96),46,24816366);
        check(Ordinary(48,512,251),48,24791140);
        check(Delayed(5,1,8,{10000000,9859449,9947682,9911304},96),48,24816369);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--fine63") {
        check(Delayed(63,1,8,{10000000,9900000},96),44,24812608);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--late63") {
        check(Delayed(63,1,8,{10000000,9900000},64),44,24816600);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--remaining") {
        constexpr Long cap=24816600;
        check(Delayed(9,1,6,{10000000,9910000},64),44,cap);
        check(Delayed(43,1,7,{10000000,9910000},64),44,cap);
        // At 5 split off the deviation at bit seven before increasing D.
        check(Ordinary(48,256,123),48,cap);
        check(Delayed(5,1,7,{10000000,9859449,9947682,9911304},96),46,cap);
        check(Delayed(11,1,8,{10000000,9900000},96),44,cap);
        check(Delayed(1,3,9,{10000000,9876766,9948135,9928259},96),46,cap);
        return 0;
    }
    if(argc!=1) throw logic_error("use no arguments, --rank22, --ordinary, --late63, --fine63, --wide19, --split19 or --remaining");
    check(Delayed(17,1,8,{10000000,9900000},64),44,24815834);
}
