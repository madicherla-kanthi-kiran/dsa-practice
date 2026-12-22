// Backtracking / greedy / bits in C++17, assert tests in main().
#include <algorithm>
#include <cassert>
#include <vector>
using namespace std;

// All subsets. Time O(n * 2^n).
void subsetsDfs(const vector<int>& nums, int start, vector<int>& path,
                vector<vector<int>>& out) {
    out.push_back(path);
    for (int i = start; i < (int)nums.size(); ++i) {
        path.push_back(nums[i]);
        subsetsDfs(nums, i + 1, path, out);
        path.pop_back();
    }
}
vector<vector<int>> subsets(const vector<int>& nums) {
    vector<vector<int>> out;
    vector<int> path;
    subsetsDfs(nums, 0, path, out);
    return out;
}

// Minimum jumps to last index, -1 if unreachable. O(n), O(1).
int minJumps(const vector<int>& nums) {
    if (nums.size() <= 1) return 0;
    int jumps = 0, currentEnd = 0, farthest = 0;
    for (int i = 0; i + 1 < (int)nums.size(); ++i) {
        farthest = max(farthest, i + nums[i]);
        if (i == currentEnd) {
            if (farthest == i) return -1;
            ++jumps;
            currentEnd = farthest;
            if (currentEnd >= (int)nums.size() - 1) return jumps;
        }
    }
    return jumps;
}

// Value appearing once, others twice. XOR, O(n), O(1).
int singleNumber(const vector<int>& nums) {
    int result = 0;
    for (int value : nums) result ^= value;
    return result;
}

int main() {
    assert(subsets({1, 2, 3}).size() == 8);
    assert(subsets({}).size() == 1);
    assert(minJumps({2, 3, 1, 1, 4}) == 2);
    assert(minJumps({1, 0, 1}) == -1);
    assert(minJumps({0}) == 0);
    assert(singleNumber({4, 1, 2, 1, 2}) == 4);
    assert(singleNumber({-1, -1, 7}) == 7);
    return 0;
}
