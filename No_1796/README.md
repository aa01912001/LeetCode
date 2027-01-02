Problem Number: 1796. Second Largest Digit in a String

Difficulty: `Easy`

## Problem Description

Given an alphanumeric string `s`, return *the **second largest** numerical digit that appears in* `s`*, or* `-1` *if it does not exist.*

An **alphanumeric** string is a string consisting of lowercase English letters and digits.

**Example:**
```
Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
```

**Constraints:**

- `1 <= s.length <= 500`
- `s` consists of only lowercase English letters and digits.
- 
## Solution Intuition

Collect the distinct digits in `s` and sort them from largest to smallest. The second one is the answer, or `-1` if there are fewer than two distinct digits.

**Time:** `O(n)`  **Space:** `O(1)` (at most 10 digits)