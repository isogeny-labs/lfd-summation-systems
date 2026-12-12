#include <m4ri/m4ri.h>
#include <bits/stdc++.h>
using namespace std;
using u=uint64_t;
using Row=vector<u>;
int n,r,D;
Row M;
unordered_map<u,int> idx;
void listmons(int start,int d,u a){
 if(!d){
  if(M.size()>=size_t(INT_MAX))throw runtime_error("too many columns");
  idx[a]=static_cast<int>(M.size());M.push_back(a);return;
 }
 for(int i=start;i<=n-d;++i) listmons(i+1,d-1,a|(1ULL<<i));
}
int main(int argc,char**argv){
 D=stoi(argv[1]);cin>>n>>r;assert(n<63&&D>=2);
 vector<Row> F(r);for(auto &f:F){int l;cin>>l;f.resize(l);for(auto &x:f)cin>>x;}
 for(int d=D;d>=0;--d)listmons(0,d,0);
 int cols=M.size(),high=0,start=0;
 for(auto x:M){high+=__builtin_popcountll(x)==D;start+=__builtin_popcountll(x)>D-2;}
 mzd_t* B=nullptr;int rank=0;
 vector<char> seen(cols);
 vector<Row> todo;
 for(int pass=0;;pass++){
  // Bound the matrix and M4RI's signed row index before multiplying.
  const size_t limit=min<size_t>(INT_MAX,50000000000ULL/cols);
  const size_t count=pass?todo.size():F.size();
  const size_t width=pass?size_t(n):size_t(cols-start);
  if(size_t(rank)>limit || (width && count>(limit-rank)/width))
   throw runtime_error("matrix too big");
  const int rows=static_cast<int>(rank+count*width);
  auto A=mzd_init(rows,cols);
  if(B){for(int i=0;i<rank;i++)mzd_copy_row(A,i,B,i);mzd_free(B);}
  int j=rank;
  auto append=[&](Row &f,u m){
   for(auto x:f){int c=idx.at(x|m);mzd_write_bit(A,j,c,!mzd_read_bit(A,j,c));}j++;
  };
  if(!pass){for(int i=start;i<cols;i++)for(auto &f:F)append(f,M[i]);}
  else for(auto&f:todo)for(int i=0;i<n;i++)append(f,1ULL<<i);
  assert(j==int(rows));todo.clear();
  rank=mzd_echelonize(A,0);B=A;
  int lower=0,aff=0,piv=-1;
  for(int i=0;i<rank;i++){
   auto row=mzd_row(A,i);
   int t=0;while(!row[t])t++;
   int c=t*64+__builtin_ctzll(row[t]);
   assert(c>piv);piv=c;
   if(c<high)continue;
   lower++;if(c>=cols-n-1)aff++;
   // Multiples of the old low span have already been included.
   // Distinct new pivots give a complementary basis.
   if(seen[c])continue;
   seen[c]=1; Row f;
   for(int a=c;a<cols;++a)if(mzd_read_bit(A,i,a))f.push_back(M[a]);
   todo.push_back(move(f));
  }
  cout<<n<<" "<<D<<" "<<pass<<" "<<rank<<" "<<lower<<" "<<aff<<endl;
  if(aff>=n||todo.empty())break;
 }
 mzd_free(B);
}
