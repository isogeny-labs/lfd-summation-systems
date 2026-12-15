// g++ -std=c++17 -O3 check_min_odd.cpp -o /tmp/odd && /tmp/odd
// Use /tmp/odd --extended for n through 22 instead of 16.
// Checks finite matrix weights only, with no infinite-depth inference.
#include <algorithm>
#include <array>
#include <cstdlib>
#include <iostream>
#include <stdexcept>
#include <string>
#include <vector>

using i64 = long long;
using Vec = std::vector<i64>;
using Digits = std::array<i64,5>;
constexpr Digits primes{998244353,985661441,943718401,935329793,918552577};
constexpr Digits generators{3,3,7,3,5};

void check(bool ok, const char* error) {
    if (!ok) throw std::runtime_error(error);
}

struct Field {
    i64 p,g;
    i64 power(i64 x,i64 n) const {
        i64 y=1;
        for (; n; n/=2,x=x*x%p) if (n&1) y=y*x%p;
        return y;
    }
    void verify() const {
        check(p>(1LL<<29) && p<(1LL<<30) && (p-1)%(1<<22)==0,"modulus size");
        for (i64 j=2; j*j<=p; j++) check(p%j!=0,"composite modulus");
        check(power(g,(p-1)/2)==p-1,"missing dyadic roots");
    }
    void transform(Vec& a,bool inverse) const {
        int n=a.size();
        for (int i=1,j=0; i<n; i++) {
            int b=n/2;
            for (; j&b; b/=2) j^=b;
            j^=b;
            if (i<j) std::swap(a[i],a[j]);
        }
        for (int m=2; m<=n; m*=2) {
            i64 w=power(g,(p-1)/m);
            if (inverse) w=power(w,p-2);
            Vec root(m/2,1);
            for (int k=1; k<m/2; k++) root[k]=root[k-1]*w%p;
            for (int j=0; j<n; j+=m) for (int k=0; k<m/2; k++) {
                i64 u=a[j+k], v=a[j+k+m/2]*root[k]%p;
                a[j+k]=u+v-(u+v>=p ? p : 0);
                a[j+k+m/2]=u-v+(u<v ? p : 0);
            }
        }
        if (inverse) {
            i64 r=power(n,p-2);
            for (auto& x:a) x=x*r%p;
        }
    }
    // Returns sum_j a[j+k] b[j] at each cyclic offset k.
    Vec corr(Vec a,Vec b) const {
        transform(a,false);
        transform(b,false);
        int n=a.size();
        for (int i=0; i<n; i++) a[i]=a[i]*b[(n-i)%n]%p;
        transform(a,true);
        return a;
    }
};

// Mixed-radix floor(199 x / 200). Multiply from the least significant
// end then divide from the most significant end, retaining the carry.
Digits reduceScore(Digits x) {
    i64 carry=0;
    for (int i=4;i>=0;i--) {
        i64 y=199*x[i]+carry;
        x[i]=y%primes[4-i];
        carry=y/primes[4-i];
    }
    for (int i=0;i<5;i++) {
        i64 y=x[i]+primes[4-i]*carry;
        x[i]=y/200;
        carry=y%200;
    }
    return x;
}

// Exact small-factor multiplication with a carry beyond the top digit.
Digits scale(Digits x,i64 factor) {
    i64 carry=0;
    for (int i=4;i>=0;i--) {
        i64 y=factor*x[i]+carry;
        x[i]=y%primes[4-i];
        carry=y/primes[4-i];
    }
    check(carry==0,"radix overflow");
    return x;
}

struct Matrix { i64 a,b,c,d; };
void run(int n, std::vector<Digits>& earlier) {
    int N=1<<n;
    Vec U(N), X(N);
    {
        // Prepend each high bit, multiplying A_0 or A_1 on the left.
        std::vector<Matrix> W(N);
        W[0]={1,0,0,1};
        for (int i=1; i<N; i*=2) for (int j=0; j<i; j++) {
            auto [a,b,c,d]=W[j];
            W[j]={a,b,a-2*c,b-2*d};
            W[i+j]={c-2*a,d-2*b,c,d};
        }
        for (int i=0; i<N; i++) {
            auto [a,b,c,d]=W[i];
            U[i]=std::abs(a)+std::abs(b)+std::abs(c)+std::abs(d);
            X[i]=a*a+b*b+c*c+d*d;
            check(U[i]<=2*N && X[i]<=2LL*N*N,"word norm");
        }
    }
    // Score for multiplier r: sum_{i,k} U[i] U[i+rk] X[k].
    // The bound 8 N^6 <= 2^135 lies below the prime product (>2^145).
    std::vector<Digits> out(N/4);
    for (int l=0; l<5; l++) {
        Field F{primes[l],generators[l]};
        i64 p=F.p;
        Vec Y=F.corr(U,U);
        Vec scores(N/4,(Y[0]*(X[0]%p)+Y[N/2]*(X[N/2]%p))%p);
        // For m=4,8,...,N pair k=±(N/m)5^j. The residues 5^j
        // generate the units modulo m up to sign and Y is even.
        for (int m=4; m<=N; m*=2) {
            Vec A(m/4), B(m/4);
            i64 r=1;
            for (int j=0; j<m/4; j++,r=r*5%m) {
                int k=r*(N/m);
                A[j]=Y[k];
                B[j]=(X[k]+X[N-k])%p;
            }
            Vec C=F.corr(A,B);
            for (int j=0; j<N/4; j++) scores[j]=(scores[j]+C[j%(m/4)])%p;
        }
        if (n<=9) {
            i64 r=1;
            for (int e=0; e<N/4; e++,r=r*5%N) {
                i64 direct=0;
                for (int i=0; i<N; i++) for (int k=0; k<N; k++)
                    direct=(direct+U[i]*U[(i+r*k)%N]%p*(X[k]%p))%p;
                check(direct==scores[e],"direct sum");
            }
        }
        // Garner mixed-radix digits, most significant stored first.
        for (int s=0; s<l; s++) {
            i64 inverse=F.power(primes[s],p-2);
            for (int j=0; j<N/4; j++)
                scores[j]=((scores[j]-out[j][4-s])%p+p)*inverse%p;
        }
        for (int j=0; j<N/4; j++) out[j][4-l]=scores[j];
    }
    if (n==3) {
        check(out[0]==out[1] && out[0]==Digits{0,0,0,0,245760},"depth 3 tie");
        return;
    }
    // 5^(N/8) = 1+N/2 mod N, representing ±(N/2-1).
    int second=N/8;
    check(out[second]<out[0],"winner");
    for (int j=1; j<N/4; j++) if (j!=second) check(out[j]<out[second],"second");
    // For r=5^j the first nonidentity bit modulo sign occurs at
    // c=2+v2(j). Check (199/200)^(n-c-1) penalization relative to 1.
    auto limit=out[0];
    for (int c=n-1;c>=2;c--) {
        int stride=1<<(c-2), lead=stride;
        for (int j=stride;j<N/4;j+=2*stride) {
            check(out[j]<limit,"first-difference envelope");
            if (out[j]>out[lead]) lead=j;
        }
        i64 r=1;
        for (int j=0;j<lead;j++) r=r*5%N;
        int odd=std::min(r,N-r);
        if (n>=12) check(std::abs(odd-(1<<c))==1,"sparse leader");
        if (c==2) check(odd==3,"first-layer leader");
        limit=reduceScore(limit);
    }
    if (n>=13) {
        // The same multiplier 5^j modulo N/4 has exponent j mod N/16.
        check(int(earlier.size())==N/16,"earlier size");
        check(out[0]>scale(earlier[0],630),"identity growth");
        for (int j=0; j<N/4; j++) {
            int i=j%(N/16);
            if (i) check(out[j]<scale(earlier[i],624),"nonidentity growth");
        }
    }
    earlier.swap(out);
    std::cout<<"depth "<<n<<" classes "<<N/4<<" best 1 second "<<N/2-1<<'\n';
}

int main(int argc,char** argv) {
    check(argc==1 || (argc==2 && std::string(argv[1])=="--extended"),"usage: odd [--extended]");
    for (int i=0; i<5; i++) {
        Field{primes[i],generators[i]}.verify();
        for (int j=0; j<i; j++) check(primes[j]!=primes[i],"duplicate modulus");
    }
    std::vector<Digits> history[2];
    for (int n=3; n<=(argc==2 ? 22 : 16); n++) run(n,history[n%2]);
}
