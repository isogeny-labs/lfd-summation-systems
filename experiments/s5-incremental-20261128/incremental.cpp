#include <cryptominisat5/cryptominisat.h>
#include <chrono>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <string>
#include <vector>

using namespace CMSat;

int main(int argc, char** argv) {
    if (argc != 20) { std::cerr << "usage: incremental CNF 16-leaf-ids seconds cap\n"; return 2; }
    std::ifstream in(argv[1]);
    if (!in) { std::cerr << "CNF missing\n"; return 2; }
    std::string token;
    unsigned vars = 0, expected = 0;
    while (in >> token) {
        if (token == "c") { std::getline(in, token); continue; }
        if (token == "p") { in >> token >> vars >> expected; break; }
        std::cerr << "bad DIMACS header\n"; return 2;
    }
    if (token != "cnf" || !vars || !expected) return 2;
    SATSolver solver;
    solver.set_num_threads(1);
    solver.set_verbosity(0);
    solver.new_vars(vars);
    std::vector<Lit> clause;
    int literal;
    unsigned count = 0;
    while (in >> literal) {
        if (literal) {
            if ((unsigned)std::abs(literal) > vars) return 2;
            clause.emplace_back((unsigned)std::abs(literal)-1, literal < 0);
        } else {
            solver.add_clause(clause);
            clause.clear();
            count++;
        }
    }
    if (count != expected || !clause.empty()) return 2;
    std::vector<unsigned> ids;
    for (int i=2; i<18; i++) {
        unsigned id = std::stoul(argv[i]);
        if (!id || id > vars) return 2;
        ids.push_back(id-1);
    }
    double seconds = std::stod(argv[18]);
    unsigned cap = std::stoul(argv[19]);
    auto start = std::chrono::steady_clock::now();
    for (unsigned model_no=0; model_no<cap; model_no++) {
        auto elapsed = std::chrono::duration<double>(std::chrono::steady_clock::now()-start).count();
        if (elapsed >= seconds) { std::cout << "s TIME " << solver.get_sum_conflicts() << "\n"; return 0; }
        solver.set_max_time(seconds-elapsed);
        lbool status = solver.solve();
        if (status == l_False) { std::cout << "s UNSAT " << solver.get_sum_conflicts() << "\n"; return 0; }
        if (status == l_Undef) { std::cout << "s TIME " << solver.get_sum_conflicts() << "\n"; return 0; }
        const auto& model = solver.get_model();
        std::string bits;
        std::vector<Lit> block;
        for (unsigned id : ids) {
            if (model[id] == l_Undef) { std::cerr << "undefined leaf bit\n"; return 3; }
            bool bit = model[id] == l_True;
            bits += bit ? '1' : '0';
            block.emplace_back(id, bit);
        }
        std::cout << "s SAT " << bits << " " << solver.get_sum_conflicts() << "\n" << std::flush;
        solver.add_clause(block);
    }
    std::cout << "s CAP " << solver.get_sum_conflicts() << "\n";
    return 0;
}
