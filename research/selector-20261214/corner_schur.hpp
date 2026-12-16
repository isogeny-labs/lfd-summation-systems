// Include after check_signed_difference.cpp. Both Schur factors have denominator 256.
namespace {
using Eleven=array<array<I,11>,11>;
Eleven L,R;
W square(I a){return W(a)*a;}
I up(W a){
    require(a>=0 && a<(W(1)<<125));
    I r=I(sqrt(double(a)))+1;
    require(r>0 && r<(I(3)<<61));
    while(square(r)<=a)++r;
    return r;
}
// P stores the first row of K and V times the remaining rows.
I prepare_form(const Form& f,int u,int v,Matrix& P,const Form* subtract=nullptr){
    int l=64*(1+u),r=25*(1-u);
    Matrix K{};
    for(int i=0;i<n;i++)for(int j=0;j<n;j++){
        auto corner=[&](const Form& z){
            return W(l+r+80*v)*z.a.a[i][j]+W(2*l-2*r)*z.b.a[i][j]+W(l+r-80*v)*z.c.a[i][j];
        };
        W t=corner(f)-(subtract?corner(*subtract):0);
        W z=t/(W(1)<<28);
        require(z>-(W(1)<<35) && z<(W(1)<<35));
        K.a[i][j]=I(z);
    }
    multiply(P,left,K);
    for(int i=0;i<n;i++){
        I total=0;
        for(I a:P.a[i])total+=abs(a);
        require(total<(I(1)<<35));
    }
    Eleven A{};
    for(int i=0;i<11;i++)for(int j=0;j<11;j++)for(int k=0;k<11;k++)
        A[i][j]+=L[i][k]*K.a[1+k][1+j];
    W sum=0;
    for(int i=0;i<11;i++)for(int j=0;j<11;j++){
        I y=0;
        for(int k=0;k<11;k++)y+=A[i][k]*R[k][j];
        sum+=square(y);
    }
    return (up(sum)+65535)/65536;
}
}
