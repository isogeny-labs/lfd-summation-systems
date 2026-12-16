#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

int main(int argc,char** argv) {
    constexpr Long cap=24828293;
    if(argc==2 && string(argv[1])=="--third") {
        cout<<"delay 1/3"<<flush;
        check(Delayed(1,3,8,{10000000,9876766,9948135,9928259},96),46,cap);
        return 0;
    }
    if(argc!=1) throw logic_error("use no arguments or --third");
    auto test=[](int m,int p,int rays){
        cout<<p<<" mod "<<m<<" rays "<<rays<<flush;
        check(Ordinary(rays,m,p),44,cap);
    };
    test(128,61,48);
    test(128,31,96);
    for(int p:{23,41}) test(128,p,64);
    for(int p:{33,95}) test(256,p,64);
    test(512,85,96);
    cout<<"delay 5"<<flush;
    check(Delayed(5,1,6,{10000000,9859449,9947682,9911304},64),44,cap);
}
