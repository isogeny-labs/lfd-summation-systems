// One-change comparison at 17 for the classes at entry ranks 17 and 18.
#define SELECTOR_QUADRATIC
#include "check_adaptive.cpp"

int main() {
    check(Delayed(17,1,8,{10000000,9900000},64),44,24815834);
}
