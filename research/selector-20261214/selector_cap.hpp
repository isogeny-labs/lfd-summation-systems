#pragma once

// Keep the original default certificates reproducible. Only the last
// integer test establishes a bound, regardless of the pilot stopping rule.
namespace {
struct SelectorCap {
    I numerator, denominator;
    double stop;
    int rays;
    constexpr I right(I weight) const {
        return weight*numerator*104/(denominator*2583);
    }
};

constexpr SelectorCap select_cap(SelectorCap original, int rays=64) {
#if defined(SELECTOR_RANK22) && defined(SELECTOR_DOUBLE_SHIFT)
    (void)original;
    (void)rays;
    return {248152,10000,24.81503,80};
#elif defined(SELECTOR_NINETEENTH) && defined(SELECTOR_DOUBLE_SHIFT)
    (void)original;
    return {248162,10000,24.81602,rays};
#elif defined(SELECTOR_EIGHTEENTH) && defined(SELECTOR_DOUBLE_SHIFT)
    (void)original;
    return {248169,10000,24.81672,rays};
#elif defined(SELECTOR_FOURTEENTH) && defined(SELECTOR_DOUBLE_SHIFT)
    (void)original;
    return {248212,10000,24.82095,rays};
#elif defined(SELECTOR_THIRTEENTH)
    (void)original;
    return {9929,400,24.82225,rays};
#elif defined(SELECTOR_TWELFTH)
    (void)original;
    return {15170,611,24.82817,rays};
#elif defined(SELECTOR_ELEVENTH)
    (void)original;
    return {22991,926,24.82817,rays};
#else
    (void)rays;
    return original;
#endif
}
}
