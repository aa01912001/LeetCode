Problem Number: 1081. Smallest Subsequence of Distinct Characters

Difficulty: `Medium`

## Problem Description

Given a string `s`, return *the lexicographically smallest subsequence of* `s` *that contains all the distinct characters of* `s` *exactly once*.

**Example 1:**
```
Input: s = "bcabc"
Output: "abc"
```
**Constraints:**

- `1 <= s.length <= 1000`
- `s` consists of lowercase English letters.

## Solution Intuition

We can use a monotonic stack to track the current lexicographically smallest subsequence, skipping any character already in the stack. When the current character is smaller than the stack's top, we check whether the top element still appears later in `s`. If so, we pop it from the stack so the current character can take an earlier position, knowing the popped element will be added back later.