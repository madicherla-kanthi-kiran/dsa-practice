// Sliding window + stack (C++17).
#include <algorithm>
#include <cassert>
#include <iostream>
#include <stack>
#include <string>
#include <unordered_map>
#include <vector>
using namespace std;

// Longest Substring Without Repeating Characters. Time O(n), space O(k).
int lengthOfLongestSubstring(const string& s) {
    unordered_map<char, int> last;
    int left = 0, best = 0;
    for (int right = 0; right < (int)s.size(); ++right) {
        auto it = last.find(s[right]);
        if (it != last.end() && it->second >= left) left = it->second + 1;
        last[s[right]] = right;
        best = max(best, right - left + 1);
    }
    return best;
}

// Valid Parentheses. Time O(n), space O(n).
bool isValidParentheses(const string& s) {
    stack<char> st;
    for (char c : s) {
        if (c == '(' || c == '[' || c == '{') st.push(c);
        else {
            if (st.empty()) return false;
            char open = st.top(); st.pop();
            if ((c == ')' && open != '(') || (c == ']' && open != '[') ||
                (c == '}' && open != '{')) return false;
        }
    }
    return st.empty();
}

// Daily Temperatures — monotonic stack. Time O(n), space O(n).
vector<int> dailyTemperatures(const vector<int>& temps) {
    vector<int> result(temps.size(), 0);
    vector<int> st;  // indices, decreasing temperatures
    for (int i = 0; i < (int)temps.size(); ++i) {
        while (!st.empty() && temps[st.back()] < temps[i]) {
            int j = st.back(); st.pop_back();
            result[j] = i - j;
        }
        st.push_back(i);
    }
    return result;
}

int main() {
    assert(lengthOfLongestSubstring("abcabcbb") == 3);
    assert(lengthOfLongestSubstring("bbbbb") == 1);
    assert(isValidParentheses("()[]{}"));
    assert(!isValidParentheses("(]"));
    assert((dailyTemperatures({73, 74, 75, 71, 69, 72, 76, 73}) ==
            vector<int>{1, 1, 4, 2, 1, 1, 0, 0}));
    cout << "window_stack: all tests passed\n";
    return 0;
}
