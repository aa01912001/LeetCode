Problem Number: 2301. Match Substring After Replacement

Difficulty: `Hard`

## Problem Description

You are given two strings `s` and `sub`. You are also given a 2D character array `mappings` where `mappings[i] = [old_i, new_i]` indicates that you may perform the following operation **any** number of times:

* **Replace** a character `old_i` of `sub` with `new_i`.

Each character in `sub` **cannot** be replaced more than once.

Return `true` if it is possible to make `sub` a substring of `s` by replacing zero or more characters according to `mappings`. Otherwise, return `false`.

A **substring** is a contiguous non-empty sequence of characters within a string.

**Example 1:**
```
Input: s = "fool3e7bar", sub = "leet", mappings = [["e","3"],["t","7"],["t","8"]]
Output: true
Explanation: Replace the first 'e' in sub with '3' and 't' in sub with '7'.
Now sub = "l3e7" is a substring of s, so we return true.
```
**Constraints:**

- `1 <= sub.length <= s.length <= 5000`
- `0 <= mappings.length <= 1000`
- `mappings[i].length == 2`
- `oldi != newi`
- `s` and `sub` consist of uppercase and lowercase English letters and digits.
- `oldi` and `newi` are either uppercase or lowercase English letters or digits.


## Solution Intuition

First, we build a hash map of sets from `mappings` so we can check in $O(1)$ time whether a character in `sub` can be replaced with a target character in `s`. Then, we try each possible starting index `i` in `s` where `sub` could fit, and check character by character whether `sub[j]` either already equals `s[i + j]` or can be mapped to it. If all characters match for any starting index, we return `True`; otherwise, we return `False`.
