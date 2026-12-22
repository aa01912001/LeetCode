Problem Number: 3545. Minimum Deletions for At Most K Distinct Characters

Difficulty: `Easy`

## Problem Description

You are given a string `s` consisting of lowercase English letters, and an integer `k`.

Your task is to delete some (possibly none) of the characters in the string so that the number of **distinct** characters in the resulting string is **at most** `k`.

Return the **minimum** number of deletions required to achieve this.

**Example:**
```
Input: s = "abc", k = 2

Output: 1

Explanation:

    s has three distinct characters: 'a', 'b' and 'c', each with a frequency of 1.
    Since we can have at most k = 2 distinct characters, remove all occurrences of any one character from the string.
    For example, removing all occurrences of 'c' results in at most k distinct characters. Thus, the answer is 1.
```

**Constraints:**

- `1 <= s.length <= 16`
- `1 <= k <= 16`
- `s` consists only of lowercase English letters.

## Solution Intuition

To keep at most `k` distinct characters, we must completely remove all but `k` of them. To delete as few characters as possible, we remove the least frequent ones.

Count how often each character appears, sort the counts, and add up the smallest `len(counts) - k` of them. If there are already `k` or fewer distinct characters, the answer is `0`.

**Time:** `O(n)`  **Space:** `O(1)` (at most 26 counts)