// DP basics + intervals (C++17).
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

// Climbing Stairs. Time O(n), space O(1).
int climbStairs(int n) {
    int a = 1, b = 1;
    for (int i = 0; i < n; ++i) { int next = a + b; a = b; b = next; }
    return a;
}

// Coin Change — fewest coins, or -1. Time O(amount * coins).
int coinChange(const vector<int>& coins, int amount) {
    const int INF = amount + 1;
    vector<int> dp(amount + 1, INF);
    dp[0] = 0;
    for (int value = 1; value <= amount; ++value)
        for (int coin : coins)
            if (coin <= value) dp[value] = min(dp[value], dp[value - coin] + 1);
    return dp[amount] == INF ? -1 : dp[amount];
}

// Merge Intervals. Time O(n log n), space O(n).
vector<vector<int>> mergeIntervals(vector<vector<int>> intervals) {
    if (intervals.empty()) return {};
    sort(intervals.begin(), intervals.end());
    vector<vector<int>> merged{intervals[0]};
    for (size_t i = 1; i < intervals.size(); ++i) {
        if (intervals[i][0] <= merged.back()[1])
            merged.back()[1] = max(merged.back()[1], intervals[i][1]);
        else
            merged.push_back(intervals[i]);
    }
    return merged;
}

int main() {
    assert(climbStairs(5) == 8);
    assert(coinChange({1, 2, 5}, 11) == 3);
    assert(coinChange({2}, 3) == -1);
    assert((mergeIntervals({{1, 3}, {2, 6}, {8, 10}, {15, 18}}) ==
            vector<vector<int>>{{1, 6}, {8, 10}, {15, 18}}));
    cout << "dp_intervals: all tests passed\n";
    return 0;
}
