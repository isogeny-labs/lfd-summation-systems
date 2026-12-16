// New residue and delay tests for thirteenth place. See thirteenth_slope.md.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

namespace {
constexpr Long cap13=24821200;

void ordinary(int m,int p,int rays=48) {
    cout<<p<<" mod "<<m<<" rays "<<rays<<flush;
    check(Ordinary(rays,m,p),44,cap13);
}

void delay(int p,int d,int rays=48,Long w=9930000) {
    cout<<p<<" D "<<d<<" rays "<<rays<<flush;
    check(Delayed(p,1,d,{10000000,w},rays),44,cap13);
}
}

int main(int argc,char** argv) {
    if(argc==2 && string(argv[1])=="--twist129") {
        check(Delayed(129,1,8,{10000000,9930000},64),44,24804838);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--centers") {
        for(int p:{257,255}) delay(p,9);
        for(int p:{127,129}) delay(p,8);
        delay(85,8,36,9925000);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--lifts") {
        delay(65,8);
        for(int p:{511,513}) delay(p,10);
        for(int p:{1023,1025}) delay(p,11);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--small") {
        for(int p:{31,33}) delay(p,8,36,9925000);
        delay(13,7,36,9925000);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--middle") {
        for(int p:{11,21,15}) delay(p,8,64,9900000);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--third") {
        cout<<"1/3 D 9 rays 64"<<flush;
        check(Delayed(1,3,9,{10000000,9876766,9948135,9928259},64),46,cap13);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--three") {
        cout<<"3 D 9 rays 64"<<flush;
        check(Delayed(3,1,9,{
            10000000,9779693,9896844,9881628,9940830,9837904,9935473,9843208,
            9974495,9804700,9920097,9858465,9955657,9823253,9924572,9854020},64),46,cap13);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--endpoint") {
        for(int p:{2049,2047}) {
            cout<<p<<" D 12 rays 36"<<flush;
            check(Delayed(p,1,12,{10000000,9930000},36),44,24822000);
        }
        return 0;
    }
    if(argc==2 && (string(argv[1])=="--endpoint12" || string(argv[1])=="--endpoint13")) {
        int c=string(argv[1])=="--endpoint12" ? 12 : 13;
        for(int p:{(1<<c)+1,(1<<c)-1}) {
            cout<<p<<" D "<<c+1<<" rays 36"<<flush;
            check(Delayed(p,1,c+1,{10000000,9930000},36),44,24822500);
        }
        return 0;
    }
    if(argc!=1) throw logic_error("use no arguments, --centers, --lifts, --middle, --third, --three, --twist129, --endpoint, --endpoint12, --endpoint13 or --small");
    for(int p:{25,27}) ordinary(64,p);
    for(int p:{51,19,45,53}) ordinary(128,p);
    for(int p:{97,35,93,47,81,125,107,115,117}) ordinary(256,p);
    for(int p:{191,223,225,235,241,245,253}) ordinary(512,p);
    ordinary(1024,509);
    ordinary(1024,171,64);
}
