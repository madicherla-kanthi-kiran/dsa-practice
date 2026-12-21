// Arrays + hash map (C++17). Build & run: see run_tests.sh
#include <algorithm>
#include <cassert>
#include <iostream>
#include <unordered_map>
#include <vector>
using namespace std;

// Two Sum — hash map. Time O(n), space O(n).
vector<int> twoSum(const vector<int>& nums, int target) {
    unordered_map<int, int> seen;
    for (int i = 0; i < (int)nums.size(); ++i) {
        auto it = seen.find(target - nums[i]);
        if (it != seen.end()) return {it->second, i};
        seen[nums[i]] = i;
    }
    return {};
}

// Maximum Subarray — Kadane. Time O(n), space O(1).
int maxSubArray(const vector<int>& nums) {
    int best = nums[0], current = nums[0];
    for (size_t i = 1; i < nums.size(); ++i) {
        current = max(nums[i], current + nums[i]);
        best = max(best, current);
    }
    return best;
}

// Product of Array Except Self — prefix/suffix. Time O(n), space O(1) extra.
vector<int> productExceptSelf(const vector<int>& nums) {
    int n = nums.size();
    vector<int> result(n, 1);
    int prefix = 1;
    for (int i = 0; i < n; ++i) { result[i] = prefix; prefix *= nums[i]; }
    int suffix = 1;
    for (int i = n - 1; i >= 0; --i) { result[i] *= suffix; suffix *= nums[i]; }
    return result;
}

int main() {
    assert((twoSum({2, 7, 11, 15}, 9) == vector<int>{0, 1}));
    assert(twoSum({1, 2}, 10).empty());
    assert(maxSubArray({-2, 1, -3, 4, -1, 2, 1, -5, 4}) == 6);
    assert(maxSubArray({-3, -1}) == -1);
    assert((productExceptSelf({1, 2, 3, 4}) == vector<int>{24, 12, 8, 6}));
    cout << "arrays_hashmap: all tests passed\n";
    return 0;
}
