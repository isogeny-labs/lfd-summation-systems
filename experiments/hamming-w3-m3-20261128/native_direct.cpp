// Complete signed pair-table relation counts for the frozen Koblitz bases.
#include <algorithm>
#include <chrono>
#include <cstdint>
#include <ctime>
#include <fstream>
#include <iostream>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

using Clock = std::chrono::steady_clock;
static double wall(Clock::time_point start) {
  return std::chrono::duration<double>(Clock::now() - start).count();
}
static double cpu(std::clock_t start) {
  return double(std::clock() - start) / CLOCKS_PER_SEC;
}

struct Point { uint32_t x=0, y=0; bool infinity=true; };
struct Target {
  Point point;
  uint64_t pair_count=0, triple_count=0, unique_pairs=0, unique_triples=0;
};
struct Cell { int n=0; uint32_t modulus=0, alpha=0; std::vector<Target> targets; };

struct Field {
  int n;
  uint32_t modulus, mask;
  uint32_t mul(uint32_t a, uint32_t b) const {
    uint32_t out=0;
    while (b) {
      if (b & 1) out ^= a;
      b >>= 1;
      a <<= 1;
      if (a & (1u << n)) a ^= modulus;
    }
    return out;
  }
  uint32_t sq(uint32_t a) const { return mul(a,a); }
  static int degree(uint64_t a) { return 63 - __builtin_clzll(a); }
  uint32_t reduce(uint64_t a) const {
    while (a >> n) a ^= uint64_t(modulus) << (degree(a)-n);
    return uint32_t(a);
  }
  uint32_t inv(uint32_t a) const {
    if (!a) throw std::runtime_error("zero inverse");
    uint64_t u=a, v=modulus, g1=1, g2=0;
    while (u != 1) {
      if (!u) throw std::runtime_error("bad modulus");
      int shift=degree(u)-degree(v);
      if (shift<0) { std::swap(u,v); std::swap(g1,g2); shift=-shift; }
      u ^= v << shift;
      g1 ^= g2 << shift;
    }
    uint32_t inverse=reduce(g1);
#ifndef NDEBUG
    if (mul(a,inverse)!=1) throw std::runtime_error("inverse check");
#endif
    return inverse;
  }
};

struct Curve {
  Field f;
  Point neg(Point p) const { if (!p.infinity) p.y ^= p.x; return p; }
  Point add(Point p, Point q) const {
    if (p.infinity) return q;
    if (q.infinity) return p;
    uint32_t lambda,x,y;
    if (p.x==q.x) {
      if (q.y==(p.x^p.y)) return {};
      lambda=p.x ^ f.mul(p.y,f.inv(p.x));
      x=f.sq(lambda)^lambda;
      y=f.sq(p.x)^f.mul(lambda^1,x);
    } else {
      lambda=f.mul(p.y^q.y,f.inv(p.x^q.x));
      x=f.sq(lambda)^lambda^p.x^q.x;
      y=f.mul(lambda,p.x^x)^x^p.y;
    }
    return {x,y,false};
  }
  bool valid(Point p) const {
    if (p.infinity) return true;
    uint32_t left=f.sq(p.y)^f.mul(p.x,p.y);
    uint32_t right=f.mul(f.sq(p.x),p.x)^1;
    return left==right;
  }
};

static uint64_t key(Point p, int n) {
  return p.infinity ? (1ull<<63) : (uint64_t(p.x)<<n) | p.y;
}
static bool equal(Point a, Point b) {
  return a.infinity==b.infinity && (a.infinity || (a.x==b.x && a.y==b.y));
}
static int rank(std::vector<uint32_t> values) {
  uint32_t pivots[32]={}; int out=0;
  for (auto x:values) while(x) {
    int bit=31-__builtin_clz(x);
    if (!pivots[bit]) { pivots[bit]=x; ++out; break; }
    x ^= pivots[bit];
  }
  return out;
}

static std::vector<Point> base(const Curve& curve, uint32_t alpha) {
  int n=curve.f.n;
  std::vector<uint32_t> nb(n); nb[0]=alpha;
  for (int i=1;i<n;++i) nb[i]=curve.f.sq(nb[i-1]);
  if (rank(nb)!=n || curve.f.sq(nb.back())!=alpha)
    throw std::runtime_error("normal basis check");
  std::vector<uint32_t> xs{0};
  for (int i=0;i<n;++i) xs.push_back(nb[i]);
  for (int i=0;i<n;++i) for(int j=i+1;j<n;++j) xs.push_back(nb[i]^nb[j]);
  for (int i=0;i<n;++i) for(int j=i+1;j<n;++j)
    for(int k=j+1;k<n;++k) xs.push_back(nb[i]^nb[j]^nb[k]);
  std::sort(xs.begin(),xs.end());
  if (std::adjacent_find(xs.begin(),xs.end())!=xs.end())
    throw std::runtime_error("duplicate basis mask");
  std::vector<int> roots(1u<<n,-1);
  for (uint32_t z=0;z<(1u<<n);++z) {
    uint32_t image=curve.f.sq(z)^z;
    if (roots[image]<0) roots[image]=int(z);
  }
  std::vector<Point> out;
  for (uint32_t x:xs) {
    if (!x) { out.push_back({0,1,false}); continue; }
    uint32_t rhs=x^curve.f.inv(curve.f.sq(x));
    if (roots[rhs]<0) continue;
    uint32_t y=curve.f.mul(x,uint32_t(roots[rhs]));
    Point p{x,y,false}, q{x,uint32_t(y^x),false};
    if (!curve.valid(p) || !curve.valid(q))
      throw std::runtime_error("base point off curve");
    out.push_back(p); out.push_back(q);
  }
  std::sort(out.begin(),out.end(),[](Point a,Point b){
    return a.x==b.x ? a.y<b.y : a.x<b.x;
  });
  return out;
}

struct PairInfo { uint32_t count=0, first_i=0, first_j=0; };
static Cell read_cell(const char* path,int desired) {
  std::ifstream in(path);
  if (!in) throw std::runtime_error("input open failed");
  for (int cell=0;cell<2;++cell) {
    Cell c; int count;
    in >> c.n >> c.modulus >> c.alpha >> count;
    if (!in) throw std::runtime_error("bad cell header");
    for(int i=0;i<count;++i) {
      int x,y; Target t;
      in >> x >> y >> t.pair_count >> t.triple_count
         >> t.unique_pairs >> t.unique_triples;
      if (!in) throw std::runtime_error("bad target row");
      t.point=x<0 ? Point{} : Point{uint32_t(x),uint32_t(y),false};
      c.targets.push_back(t);
    }
    if(c.n==desired) return c;
  }
  throw std::runtime_error("degree missing");
}

int main(int argc,char** argv) {
  try {
    if(argc!=3) throw std::runtime_error("usage: native_direct INPUT DEGREE");
    auto process_start=Clock::now(); auto process_cpu=std::clock();
    Cell cell=read_cell(argv[1],std::stoi(argv[2]));
    Curve curve{{cell.n,cell.modulus,uint32_t((1u<<cell.n)-1)}};
    auto setup_start=Clock::now(); auto setup_cpu=std::clock();
    auto points=base(curve,cell.alpha);
    double setup_wall=wall(setup_start), setup_cpu_seconds=cpu(setup_cpu);
    auto pair_start=Clock::now(); auto pair_cpu=std::clock();
    std::unordered_map<uint64_t,PairInfo> table;
    table.reserve((1u<<cell.n));
    for(uint32_t i=0;i<points.size();++i) for(uint32_t j=0;j<points.size();++j) {
      Point sum=curve.add(points[i],points[j]);
      uint64_t k=key(sum,cell.n);
      auto [it,inserted]=table.try_emplace(k,PairInfo{0,i,j});
      ++it->second.count;
    }
    double pair_wall=wall(pair_start), pair_cpu_seconds=cpu(pair_cpu);
    std::unordered_map<uint64_t,bool> membership;
    membership.reserve(points.size()*2);
    for(Point p:points) membership.emplace(key(p,cell.n),true);
    uint64_t ordered3_total=0, unique3_total=0;
    double query_wall=0, query_cpu=0, max_query_wall=0;
    for(const Target& target:cell.targets) {
      auto query_start=Clock::now(); auto query_cpu_start=std::clock();
      auto pit=table.find(key(target.point,cell.n));
      uint64_t pairs=pit==table.end()?0:pit->second.count;
      uint64_t triples=0, diagonal=0, repeated=0, all_equal=0;
      bool witness=false;
      for(uint32_t i=0;i<points.size();++i) {
        Point twice=curve.add(points[i],points[i]);
        if(equal(twice,target.point)) ++diagonal;
        Point complement=curve.add(target.point,curve.neg(points[i]));
        auto it=table.find(key(complement,cell.n));
        if(it!=table.end()) {
          triples+=it->second.count;
          if(!witness) {
            Point check=curve.add(points[i],curve.add(
                points[it->second.first_i],points[it->second.first_j]));
            if(!equal(check,target.point)) throw std::runtime_error("bad witness");
            witness=true;
          }
        }
        if(equal(curve.add(twice,points[i]),target.point)) ++all_equal;
      }
      // Exact repeated-point count from the base-membership hash.
      for(Point p:points) membership.emplace(key(p,cell.n),true);
      for(Point p:points) {
        Point twice=curve.add(p,p);
        Point remaining=curve.add(target.point,curve.neg(twice));
        if(membership.count(key(remaining,cell.n))) ++repeated;
      }
      if((pairs+diagonal)%2 || (triples+3*repeated+2*all_equal)%6)
        throw std::runtime_error("orbit count divisibility");
      uint64_t up=(pairs+diagonal)/2;
      uint64_t ut=(triples+3*repeated+2*all_equal)/6;
      if(pairs!=target.pair_count || triples!=target.triple_count ||
         up!=target.unique_pairs || ut!=target.unique_triples ||
         witness!=(triples>0)) throw std::runtime_error("frozen count mismatch");
      double w=wall(query_start), c=cpu(query_cpu_start);
      query_wall+=w; query_cpu+=c;
      max_query_wall=std::max(max_query_wall,w);
      ordered3_total+=triples; unique3_total+=ut;
    }
    std::cout << "{\"n\":" << cell.n
      << ",\"base_points\":" << points.size()
      << ",\"distinct_pair_sums\":" << table.size()
      << ",\"targets_checked\":" << cell.targets.size()
      << ",\"ordered_triples\":" << ordered3_total
      << ",\"unordered_triples\":" << unique3_total
      << ",\"setup_wall\":" << setup_wall
      << ",\"setup_cpu\":" << setup_cpu_seconds
      << ",\"pair_wall\":" << pair_wall
      << ",\"pair_cpu\":" << pair_cpu_seconds
      << ",\"query_wall\":" << query_wall
      << ",\"query_cpu\":" << query_cpu
      << ",\"max_query_wall\":" << max_query_wall
      << ",\"process_wall\":" << wall(process_start)
      << ",\"process_cpu\":" << cpu(process_cpu) << "}\n";
  } catch(const std::exception& e) {
    std::cerr << e.what() << "\n"; return 1;
  }
}
