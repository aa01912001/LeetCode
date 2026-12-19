Problem Number: 1961. Check If String Is a Prefix of Array

Difficulty: `Easy`

## Problem Description

Given a string `s` and an array of strings `words`, determine whether `s` is a **prefix string** of `words`.

A string `s` is a **prefix string** of `words` if `s` can be made by concatenating the first `k` strings in `words` for some **positive** `k` no larger than `words.length`.

Return `true` *if* `s` *is a **prefix string** of* `words`*, or* `false` *otherwise.*

**Example:**
```
Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.
```

**Constraints:**

- `1 <= words.length <= 100`
- `1 <= words[i].length <= 20`
- `1 <= s.length <= 1000`
- `words[i]` and `s` consist of only lowercase English letters.

## Solution Intuition

Instead of gluing the words together, we compare them against `s` piece by piece.

Starting at the front of `s`, each word must match the next part of `s`. If any word doesn't match, `s` can't be a prefix string. If the matched parts cover all of `s` exactly, it is one.

If we run out of words before reaching the end of `s`, the answer is false.

This checks each character of `s` at most once and uses no extra string.

**Time:** `O(|s|)`  **Space:** `O(1)`