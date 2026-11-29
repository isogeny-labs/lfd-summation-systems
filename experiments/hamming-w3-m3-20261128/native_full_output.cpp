// Full-output counterpart to the frozen native counting oracle.
// Reuse its independently implemented field and curve law without changing
// the source hash of the prior counting measurement.
#if defined(__clang__)
#pragma clang diagnostic push
#pragma clang diagnostic ignored "-Wreturn-type"
#endif
#define main native_counting_main
#include "native_direct.cpp"
#undef main
#if defined(__clang__)
#pragma clang diagnostic pop
#endif

struct PairRow { uint64_t sum; uint16_t j, k; };

int main(int argc, char** argv) {
  try {
    if (argc != 4)
      throw std::runtime_error("usage: native_full_output INPUT DEGREE ROWS_PATH");
    auto process_start=Clock::now(); auto process_cpu=std::clock();
    Cell cell=read_cell(argv[1],std::stoi(argv[2]));
    Curve curve{{cell.n,cell.modulus,uint32_t((1u<<cell.n)-1)}};
    auto setup_start=Clock::now(); auto setup_cpu=std::clock();
    auto points=base(curve,cell.alpha);
    double setup_wall=wall(setup_start),setup_cpu_seconds=cpu(setup_cpu);

    auto pair_start=Clock::now(); auto pair_cpu=std::clock();
    std::vector<PairRow> pairs;
    pairs.reserve(points.size()*(points.size()+1)/2);
    for (uint32_t j=0;j<points.size();++j)
      for (uint32_t k=j;k<points.size();++k)
        pairs.push_back({key(curve.add(points[j],points[k]),cell.n),
                         uint16_t(j),uint16_t(k)});
    std::sort(pairs.begin(),pairs.end(),[](const PairRow& a,const PairRow& b){
      if(a.sum!=b.sum) return a.sum<b.sum;
      if(a.j!=b.j) return a.j<b.j;
      return a.k<b.k;
    });
    size_t distinct=0;
    for(size_t t=0;t<pairs.size();++t)
      if(t==0 || pairs[t].sum!=pairs[t-1].sum) ++distinct;
    double pair_wall=wall(pair_start),pair_cpu_seconds=cpu(pair_cpu);

    std::ofstream rows(argv[3],std::ios::binary);
    if(!rows) throw std::runtime_error("row output open failed");
    double query_wall=0,query_cpu=0,max_query_wall=0;
    uint64_t emitted=0;
    std::vector<double> target_wall, target_cpu;
    for(uint32_t t=0;t<cell.targets.size();++t) {
      auto query_start=Clock::now(); auto query_cpu_start=std::clock();
      uint64_t count=0;
      for(uint32_t i=0;i<points.size();++i) {
        Point complement=curve.add(cell.targets[t].point,curve.neg(points[i]));
        uint64_t wanted=key(complement,cell.n);
        auto it=std::lower_bound(pairs.begin(),pairs.end(),wanted,
          [](const PairRow& row,uint64_t value){ return row.sum<value; });
        for(;it!=pairs.end() && it->sum==wanted;++it) {
          if(it->j<i) continue;
          Point sum=curve.add(points[i],curve.add(points[it->j],points[it->k]));
          if(!equal(sum,cell.targets[t].point))
            throw std::runtime_error("emitted row failed group law");
          rows << t << ' ' << i << ' ' << it->j << ' ' << it->k << '\n';
          ++count;
        }
      }
      rows.flush();
      if(!rows || count!=cell.targets[t].unique_triples)
        throw std::runtime_error("row count or serialization mismatch");
      double w=wall(query_start), c=cpu(query_cpu_start);
      target_wall.push_back(w); target_cpu.push_back(c);
      query_wall+=w; query_cpu+=c; max_query_wall=std::max(max_query_wall,w);
      emitted+=count;
    }
    rows.close();
    if(!rows) throw std::runtime_error("row close failed");
    std::cout << "{\"n\":" << cell.n
      << ",\"base_points\":" << points.size()
      << ",\"unordered_pair_attempts\":" << pairs.size()
      << ",\"distinct_pair_sums\":" << distinct
      << ",\"targets_checked\":" << cell.targets.size()
      << ",\"rows_emitted\":" << emitted
      << ",\"setup_wall\":" << setup_wall
      << ",\"setup_cpu\":" << setup_cpu_seconds
      << ",\"pair_wall\":" << pair_wall
      << ",\"pair_cpu\":" << pair_cpu_seconds
      << ",\"query_wall\":" << query_wall
      << ",\"query_cpu\":" << query_cpu
      << ",\"max_query_wall\":" << max_query_wall
      << ",\"target_wall\":[";
    for(size_t t=0;t<target_wall.size();++t) {
      if(t) std::cout << ',';
      std::cout << target_wall[t];
    }
    std::cout << "],\"target_cpu\":[";
    for(size_t t=0;t<target_cpu.size();++t) {
      if(t) std::cout << ',';
      std::cout << target_cpu[t];
    }
    std::cout << "],\"process_wall\":" << wall(process_start)
      << ",\"process_cpu\":" << cpu(process_cpu) << "}\n";
  } catch(const std::exception& e) {
    std::cerr << e.what() << '\n'; return 1;
  }
}
