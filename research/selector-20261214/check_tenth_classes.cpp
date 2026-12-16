// Additional upper comparisons after the ninth proof. See tenth_slope.md.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

int main(int argc,char** argv) {
    constexpr Long cap=24830100;
    if(argc==2 && string(argv[1])=="--centers") {
        for(int p:{63,65}) {
            cout<<"delay "<<p<<" D 7"<<flush;
            check(Delayed(p,1,7,{10000000,9900000},96),44,cap);
        }
        return 0;
    }
    if(argc==2 && string(argv[1])=="--third") {
        cout<<"delay 1/3"<<flush;
        check(Delayed(1,3,8,{10000000,9890603,9954106,9936204},96),46,cap);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--three") {
        cout<<"delay 3"<<flush;
        check(Delayed(3,1,7,{
            10000000,9779693,9896844,9881628,9940830,9837904,9935473,9843208,
            9974495,9804700,9920097,9858465,9955657,9823253,9924572,9854020},96),42,cap);
        return 0;
    }
    auto ordinary=[](int modulus,int p,int rays) {
        cout<<p<<" mod "<<modulus<<" rays "<<rays<<flush;
        check(Ordinary(rays,modulus,p),44,cap);
    };
    if(argc==2 && string(argv[1])=="--lifts") {
        for(int p:{127,129}) ordinary(512,p,64);
        for(int p:{255,257}) ordinary(1024,p,64);
        return 0;
    }
    if(argc==2 && string(argv[1])=="--high-lifts") {
        for(int p:{511,1023,2047}) {
            int m=2*(p+1),rays=p==2047 ? 64 : 96;
            cout<<p<<" mod "<<m<<" rays "<<rays<<flush;
            check(Ordinary(rays,m,p),48,cap);
        }
        return 0;
    }
    if(argc!=1)
        throw logic_error("use no arguments, --centers, --third, --three, --lifts or --high-lifts");
    ordinary(64,13,64);
    ordinary(64,19,64);
    ordinary(64,23,96);
    ordinary(128,49,48);
    ordinary(128,47,96);
    ordinary(128,33,96);
    cout<<"delay 7"<<flush;
    check(Delayed(7,1,6,{10000000,9925000},48),44,cap);
    cout<<"delay 9"<<flush;
    check(Delayed(9,1,6,{10000000,9900000},96),44,cap);
    cout<<"delay 43"<<flush;
    check(Delayed(43,1,7,{10000000,9900000},96),44,cap);
}
