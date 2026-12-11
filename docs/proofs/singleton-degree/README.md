# Singleton degree bounds

Start with [the base argument](proof.md), then [the effective extension](effective.md). These are working mathematical manuscripts awaiting independent review. They concern binary coordinate equations and their iterative closure.

From this directory use Python 3.10+ with assertions enabled.

    python3 verify_effective.py | diff - effective-checks.txt
    python3 check.py | diff - checks.txt
    python3 extension.py | diff - extension.txt

The degree-two table tests do not run the unbounded search. The separate witness directory holds the finite matrix check. Use python3 verify.py --quick there for the solution counts, or make test and python3 verify.py with a C++17 compiler and M4RI installed for both full calculations. The latter may take several minutes and several GB of memory.

The [fixed-coefficient sequel](fixed.md) treats a prescribed curve and target over nested extensions. Run its scalar experiment with

    python3 verify_fixed.py | diff - fixed-checks.txt

This finite check exercises the scalar enlargement and the exceptional diagonal-root condition.
