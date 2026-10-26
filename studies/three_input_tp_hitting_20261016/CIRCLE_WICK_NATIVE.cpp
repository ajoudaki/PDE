// Bounded, deterministic arithmetic for CIRCLE_WICK_SPARSE.py.
// No truncation, Gaussian sampling, covariance inversion, or rank decision.
// A key has 32 unsigned 16-bit exponents, little-endian in eight uint64 limbs.
// All C functions return before modifying output buffers when a guard fails.
// Build: g++ -std=c++11 -O3 -fPIC -shared CIRCLE_WICK_NATIVE.cpp -o library.so

#include <algorithm>
#include <chrono>
#include <climits>
#include <cmath>
#include <cstddef>
#include <cstdint>
#include <cstring>
#include <exception>
#include <limits>
#include <new>
#include <stdexcept>
#include <string>
#include <unordered_map>
#include <vector>

namespace {
thread_local std::string last_error;

struct Failure : std::runtime_error {
    int code;
    Failure(int c, const std::string& text) : std::runtime_error(text), code(c) {}
};

struct Key {
    uint64_t limb[8];
    Key() : limb{} {}
    explicit Key(const uint64_t* p) { std::memcpy(limb, p, sizeof(limb)); }
    bool operator==(const Key& other) const {
        return std::memcmp(limb, other.limb, sizeof(limb)) == 0;
    }
    unsigned exponent(int i) const {
        return static_cast<unsigned>((limb[i / 4] >> (16 * (i % 4))) & 65535U);
    }
    void subtract(int i, unsigned count = 1) {
        limb[i / 4] -= static_cast<uint64_t>(count) << (16 * (i % 4));
    }
    bool zero() const {
        for (int i = 0; i < 8; ++i) if (limb[i]) return false;
        return true;
    }
};

struct KeyHash {
    size_t operator()(const Key& key) const {
        uint64_t hash = UINT64_C(0x9e3779b97f4a7c15);
        for (int i = 0; i < 8; ++i) {
            uint64_t x = key.limb[i] + UINT64_C(0x9e3779b97f4a7c15);
            x = (x ^ (x >> 30)) * UINT64_C(0xbf58476d1ce4e5b9);
            x = (x ^ (x >> 27)) * UINT64_C(0x94d049bb133111eb);
            x ^= x >> 31;
            hash ^= x + UINT64_C(0x9e3779b97f4a7c15) + (hash << 6) + (hash >> 2);
        }
        return static_cast<size_t>(hash);
    }
};

Key add_keys(const Key& a, const Key& b) {
    Key out;
    uint64_t carry = 0;
    for (int i = 0; i < 8; ++i) {
        const uint64_t first = a.limb[i] + b.limb[i];
        const uint64_t c1 = first < a.limb[i];
        out.limb[i] = first + carry;
        const uint64_t c2 = out.limb[i] < first;
        carry = c1 | c2;
    }
    // Per-coordinate maxima are checked once before entering the convolution.
    // They exclude both an exponent carry and a carry beyond the eighth limb.
    return out;
}

class Deadline {
    typedef std::chrono::steady_clock Clock;
    Clock::time_point started;
    double seconds;
public:
    explicit Deadline(double limit) : started(Clock::now()), seconds(limit) {
        if (!std::isfinite(limit) || limit <= 0)
            throw Failure(-1, "time_limit_must_be_positive_and_finite");
    }
    void check() const {
        if (std::chrono::duration<double>(Clock::now() - started).count() >= seconds)
            throw Failure(-2, "execution_time_limit");
    }
};

void finite(long double x, const char* message) {
    if (!std::isfinite(x)) throw Failure(-3, message);
}

int report_exception() {
    try { throw; }
    catch (const Failure& error) { last_error = error.what(); return error.code; }
    catch (const std::bad_alloc&) { last_error = "native_allocation_failure"; return -4; }
    catch (const std::exception& error) { last_error = error.what(); return -5; }
    catch (...) { last_error = "unknown_native_exception"; return -5; }
}

struct WickState {
    typedef std::unordered_map<Key, long double, KeyHash> Moments;
    int independent_roots;
    int dimension;
    size_t max_moments;
    size_t calls;
    std::vector<long double> covariance;
    Moments moments;
    Deadline* deadline;

    WickState(int roots, size_t limit)
        : independent_roots(roots), dimension(0), max_moments(limit), calls(0),
          deadline(NULL) {
        if (roots < 0 || roots > 32 || limit == 0)
            throw Failure(-1, "invalid_wick_configuration");
        moments.reserve(std::min<size_t>(limit, 65536));
    }

    long double moment(const Key& original, unsigned depth = 0) {
        Moments::const_iterator found = moments.find(original);
        if (found != moments.end()) return found->second;
        if (depth >= 4096) throw Failure(-2, "wick_recursion_depth_limit");
        if (calls >= max_moments) throw Failure(-2, "gaussian_moment_cache_limit");
        ++calls;
        if ((calls & 1023U) == 0) deadline->check();

        Key key = original;
        long double factor = 1;
        for (int i = 0; i < independent_roots; ++i) {
            const unsigned exponent = key.exponent(i);
            if (exponent & 1U) {
                moments.emplace(original, 0);
                return 0;
            }
            for (unsigned j = 1; j < exponent; j += 2) factor *= j;
            finite(factor, "nonfinite_independent_root_moment");
            key.subtract(i, exponent);
        }
        if (key.zero()) {
            moments.emplace(original, factor);
            return factor;
        }

        unsigned exponents[32] = {};
        unsigned degree = 0;
        int i = -1;
        for (int j = independent_roots; j < dimension; ++j) {
            exponents[j] = key.exponent(j);
            degree += exponents[j];
            if (exponents[j]) i = j;
        }
        if (degree & 1U) {
            moments.emplace(original, 0);
            return 0;
        }
        // wick_eval validates that no key has a coordinate beyond dimension.
        if (i < 0) throw Failure(-1, "wick_key_outside_covariance");
        Key rest = key;
        rest.subtract(i);
        long double result = 0;
        for (int j = independent_roots; j <= i; ++j) {
            const unsigned multiplicity = exponents[j] - (i == j ? 1U : 0U);
            const long double cov = covariance[static_cast<size_t>(i) * dimension + j];
            if (multiplicity && cov != 0) {
                Key smaller = rest;
                smaller.subtract(j);
                // Keep the Python reference's ascending j order and operation grouping.
                result += (static_cast<long double>(multiplicity) * cov) *
                          moment(smaller, depth + 1);
                finite(result, "nonfinite_gaussian_moment");
            }
        }
        result *= factor;
        finite(result, "nonfinite_gaussian_moment");
        moments.emplace(original, result);
        return result;
    }
};
}  // namespace

extern "C" {

const char* wick_error() { return last_error.c_str(); }

int poly_mul(const uint64_t* ka, const long double* va, size_t na,
             const uint64_t* kb, const long double* vb, size_t nb,
             uint64_t* outkeys, long double* outvals,
             size_t max_terms, double time_limit) {
    last_error.clear();
    try {
        Deadline deadline(time_limit);
        if ((!ka || !va) && na) throw Failure(-1, "null_left_polynomial");
        if ((!kb || !vb) && nb) throw Failure(-1, "null_right_polynomial");
        if (!na || !nb) return 0;
        if (!outkeys || !outvals || max_terms == 0 || max_terms > INT_MAX)
            throw Failure(-1, "invalid_polynomial_output_capacity");
        if (na > std::numeric_limits<size_t>::max() / 8 ||
            nb > std::numeric_limits<size_t>::max() / 8)
            throw Failure(-1, "polynomial_input_size_overflow");
        unsigned maxima_a[32] = {}, maxima_b[32] = {};
        for (size_t row = 0; row < na; ++row) {
            if ((row & 4095U) == 0) deadline.check();
            const Key key(ka + 8 * row);
            finite(va[row], "nonfinite_polynomial_input");
            for (int i = 0; i < 32; ++i) maxima_a[i] = std::max(maxima_a[i], key.exponent(i));
        }
        for (size_t row = 0; row < nb; ++row) {
            if ((row & 4095U) == 0) deadline.check();
            const Key key(kb + 8 * row);
            finite(vb[row], "nonfinite_polynomial_input");
            for (int i = 0; i < 32; ++i) maxima_b[i] = std::max(maxima_b[i], key.exponent(i));
        }
        for (int i = 0; i < 32; ++i)
            if (maxima_a[i] + maxima_b[i] > 65535U)
                throw Failure(-1, "packed_exponent_overflow");

        typedef std::unordered_map<Key, long double, KeyHash> Polynomial;
        Polynomial output;
        size_t reserve = max_terms;
        if (na <= max_terms / nb) reserve = na * nb;
        output.reserve(reserve);
        size_t operations = 0;
        for (size_t a = 0; a < na; ++a) {
            const Key left(ka + 8 * a);
            for (size_t b = 0; b < nb; ++b) {
                if ((operations++ & 4095U) == 0) deadline.check();
                const Key key = add_keys(left, Key(kb + 8 * b));
                const long double product = va[a] * vb[b];
                finite(product, "nonfinite_polynomial_product");
                Polynomial::iterator found = output.find(key);
                if (found == output.end()) {
                    if (output.size() >= max_terms)
                        throw Failure(-2, "polynomial_term_limit");
                    output.emplace(key, product);
                } else {
                    found->second += product;
                    finite(found->second, "nonfinite_polynomial_sum");
                }
            }
        }
        deadline.check();
        size_t count = 0;
        for (Polynomial::const_iterator it = output.begin(); it != output.end(); ++it) {
            if (it->second != 0) {
                std::memcpy(outkeys + 8 * count, it->first.limb, sizeof(it->first.limb));
                outvals[count++] = it->second;
            }
        }
        return static_cast<int>(count);
    } catch (...) { return report_exception(); }
}

void* wick_create(int independent_roots, size_t max_moments) {
    last_error.clear();
    try { return new WickState(independent_roots, max_moments); }
    catch (...) { report_exception(); return NULL; }
}

int wick_set_cov(void* pointer, const long double* covariance, int dimension) {
    last_error.clear();
    try {
        if (!pointer || dimension < 0 || dimension > 32 || (!covariance && dimension))
            throw Failure(-1, "invalid_wick_covariance");
        WickState& state = *static_cast<WickState*>(pointer);
        if (dimension < state.independent_roots)
            throw Failure(-1, "covariance_omits_independent_roots");
        for (int i = 0; i < dimension; ++i)
            for (int j = 0; j < dimension; ++j) {
                const long double value = covariance[static_cast<size_t>(i) * dimension + j];
                finite(value, "nonfinite_covariance_entry");
                if ((i < state.independent_roots || j < state.independent_roots) &&
                    value != (i == j ? 1 : 0))
                    throw Failure(-1, "independent_roots_require_identity_covariance_block");
            }
        bool preserve = dimension >= state.dimension;
        for (int i = 0; preserve && i < state.dimension; ++i)
            for (int j = 0; j < state.dimension; ++j)
                if (covariance[static_cast<size_t>(i) * dimension + j] !=
                    state.covariance[static_cast<size_t>(i) * state.dimension + j]) {
                    preserve = false;
                    break;
                }
        std::vector<long double> next;
        if (dimension) next.assign(covariance, covariance + static_cast<size_t>(dimension) * dimension);
        state.covariance.swap(next);
        state.dimension = dimension;
        if (!preserve) {
            state.moments.clear();
            state.calls = 0;
        }
        return 0;
    } catch (...) { return report_exception(); }
}

int wick_eval(void* pointer, const uint64_t* keys, const long double* values,
              size_t n, long double* out, double time_limit) {
    last_error.clear();
    try {
        Deadline deadline(time_limit);
        if (!pointer || !out || ((!keys || !values) && n) ||
            n > std::numeric_limits<size_t>::max() / 8)
            throw Failure(-1, "invalid_wick_evaluation_arguments");
        WickState& state = *static_cast<WickState*>(pointer);
        state.deadline = &deadline;
        struct ClearDeadline {
            WickState& state;
            explicit ClearDeadline(WickState& s) : state(s) {}
            ~ClearDeadline() { state.deadline = NULL; }
        } clear_deadline(state);
        long double result = 0;
        for (size_t row = 0; row < n; ++row) {
            if ((row & 1023U) == 0) deadline.check();
            const Key key(keys + 8 * row);
            for (int i = state.dimension; i < 32; ++i)
                if (key.exponent(i)) throw Failure(-1, "wick_key_outside_covariance");
            finite(values[row], "nonfinite_polynomial_input");
            result += values[row] * state.moment(key);
            finite(result, "nonfinite_wick_contraction");
        }
        deadline.check();
        *out = result;
        return 0;
    } catch (...) { return report_exception(); }
}

size_t wick_calls(void* pointer) {
    return pointer ? static_cast<WickState*>(pointer)->calls : 0;
}

void wick_free(void* pointer) { delete static_cast<WickState*>(pointer); }

}  // extern "C"
