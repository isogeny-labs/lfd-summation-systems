// E has shape (128,3,128,3,128,3) at scale 2^51.
void three_quadratics(const Vec& E,const Vec& Z){
    constexpr int m=3*k, stride=k*k, scale=1<<20;
    // Truncate from 2^51 to 2^38 and collect the three quadratic
    // indices before the remaining two basis indices.
    vector<int32_t> folded(E.size());
    for(int i=0;i<m;i++)for(int j=0;j<m;j++)for(int l=0;l<m;l++){
        I v=E[(i*m+j)*m+l]/8192;
        CHECK(-83000000<=v && v<=83000000);
        int index=9*i+3*(j%3)+l%3;
        folded[index*stride+(j/3)*k+l/3]=int32_t(v);
    }
    // Squaring gives five monomials per input. Exchanging i,j and
    // a,b together preserves their bucket, so count i>j twice.
    using Block=array<W,125>;
    vector<Block> gram(static_cast<size_t>(k)*(k+1)/2);
    #pragma omp parallel for schedule(dynamic)
    for(int i=0;i<k;++i)for(int j=0;j<=i;++j){
        Block& g=gram[i*(i+1)/2+j];
        for(int a=0;a<27;++a)for(int b=0;b<27;++b){
            auto u=&folded[(27*i+a)*stride],v=&folded[(27*j+b)*stride];
            I sum=0;
            #pragma omp simd reduction(+:sum)
            for(int l=0;l<stride;l++)sum+=I(u[l])*v[l];
            int t=0,w=i==j?1:2;
            for(int div:{9,3,1}){
                int x=a/div%3,y=b/div%3;
                t=5*t+x+y;
                w*=(x==1?24:17)*(y==1?24:17);
            }
            g[t]+=W(sum)*w;
        }
    }
    cout<<"quartic Gram built"<<endl;
#ifndef RETUNED_208
    constexpr int dirs[8][2]={{1,0},{5,1},{5,2},{3,2},{1,1},{2,3},{2,5},{1,5}};
    array<I,5> powers[16];
    I den[16];
    for(int i=0;i<16;i++){
        int x=dirs[i%8][0],y=dirs[i%8][1];
        if(i>=8){swap(x,y);x=-x;}
        den[i]=(x*x+y*y)*(x*x+y*y);
        for(int j=0;j<5;j++){
            I w=1;
            for(int l=0;l<4;l++)w*=l<j?y:x;
            powers[i][j]=w;
        }
    }
    vector<I> peak(D);
#endif
    if(cells::path)cells::poly.resize(D);
    #pragma omp parallel for
    for(int a=0;a<D;a++){
        I row[k];
        for(int i=0;i<k;i++){
            row[i]=Z[a*k+i]/(S/scale);
            CHECK(-scale-11<=row[i] && row[i]<=scale+11);
        }
        Block q{};
        for(int i=0;i<k;++i)for(int j=0;j<=i;++j){
            I w=row[i]*row[j];
            auto& g=gram[i*(i+1)/2+j];
            for(int t=0;t<125;t++)q[t]+=g[t]*w;
        }
        // Remove 90 binary places. The rational verifier restores
        // the rounding error on triples of unit columns.
        I c[125];
        for(int t=0;t<125;t++){
            W z=q[t]/(W(1)<<90);
            CHECK(z>=-2147483648LL && z<=2147483647LL);
            c[t]=I(z);
        }
        if(cells::path)copy_n(c,125,cells::poly[a].begin());
#ifndef RETUNED_208
        for(int i=0;i<16;i++){
            I a1[25]={};
            for(int h=0;h<5;h++)for(int j=0;j<25;j++)a1[j]+=powers[i][h]*c[h*25+j];
            for(int j=0;j<16;j++){
                I a2[5]={};
                for(int h=0;h<5;h++)for(int l=0;l<5;l++)a2[l]+=powers[j][h]*a1[h*5+l];
                for(int l=0;l<16;l++){
                    I sum=0;
                    for(int h=0;h<5;h++)sum+=powers[l][h]*a2[h];
                    I norm=den[i]*den[j]*den[l];
                    if(sum>peak[a]*norm)peak[a]=(sum+norm-1)/norm;
                }
            }
        }
#endif
    }
#ifndef RETUNED_208
    constexpr I limits[]={501790,579403,587160,600326};
    for(int j=0;j<4;j++){
        I value=0;int at=-1;
        for(int a=0;a<D;a++)if(tier[a]==j && peak[a]>value){value=peak[a];at=a;}
        CHECK(value<=limits[j]);
        // In the geometric mean over cyclic placements each row supplies
        // its own squared norm. Keep the joint maximum, including rounding.
        I joint=0;
        int leader=-1;
        for(int a=0;a<D;a++)if(tier[a]==j){
            W norm=0;
            for(int i=0;i<k;i++)norm+=sq(Z[a*k+i]);
            I u=I((norm*1000000+sq(S)-1)/sq(S));
            CHECK(0<=u && u<=1000021);
            constexpr I den=1000000000000LL;
            I bound=((peak[a]+2)*u*u+den-1)/den;
            I divisor=I(parent_floor[a])*parent_floor[a];
            I ratio=(bound*100000000+divisor-1)/divisor;
            if(ratio>joint){joint=ratio;leader=a;}
        }
        constexpr I joint_limits[]={851068,1443064,1263625,1167699};
        CHECK(leader>=0 && joint<=joint_limits[j]);
        cout<<"tier "<<j<<" joint "<<joint<<" at "<<leader
            <<" parent "<<parent_floor[leader]<<" peak "<<peak[leader]<<endl;
        cout<<"tier "<<j<<" max "<<value<<" at "<<at<<endl;
    }
#endif
    if(cells::path)cells::finish(Z);
}
