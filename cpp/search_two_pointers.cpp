// Binary search + two pointers (C++17).
#include <algorithm>
#include <cassert>
#include <iostream>
#include <vector>
using namespace std;

// Binary Search. Time O(log n), space O(1).
int binarySearch(const vector<int>& nums, int target) {
    int left = 0, right = (int)nums.size() - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (nums[mid] == target) return mid;
        if (nums[mid] < target) left = mid + 1; else right = mid - 1;
    }
    return -1;
}

// Search in Rotated Sorted Array. Time O(log n), space O(1).
int rotatedSearch(const vector<int>& nums, int target) {
    int left = 0, right = (int)nums.size() - 1;
    while (left <= right) {
        int mid = left + (right - left) / 2;
        if (nums[mid] == target) return mid;
        if (nums[left] <= nums[mid]) {
            if (nums[left] <= target && target < nums[mid]) right = mid - 1;
            else left = mid + 1;
        } else {
            if (nums[mid] < target && target <= nums[right]) left = mid + 1;
            else right = mid - 1;
        }
    }
    return -1;
}

// Container With Most Water. Time O(n), space O(1).
int maxArea(const vector<int>& height) {
    int left = 0, right = (int)height.size() - 1, best = 0;
    while (left < right) {
        best = max(best, min(height[left], height[right]) * (right - left));
        if (height[left] < height[right]) ++left; else --right;
    }
    return best;
}

int main() {
    assert(binarySearch({-1, 0, 3, 5, 9, 12}, 9) == 4);
    assert(binarySearch({-1, 0, 3}, 2) == -1);
    assert(rotatedSearch({4, 5, 6, 7, 0, 1, 2}, 0) == 4);
    assert(rotatedSearch({4, 5, 6, 7, 0, 1, 2}, 3) == -1);
    assert(maxArea({1, 8, 6, 2, 5, 4, 8, 3, 7}) == 49);
    cout << "search_two_pointers: all tests passed\n";
    return 0;
}
