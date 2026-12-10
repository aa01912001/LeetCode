Problem Number: 2295. Replace Elements in an Array

Difficulty: `Medium`

## Problem Description

You are given two strings `s` and `sub`. You are also given a 2D character array `mappings` where `mappings[i] = [old_i, new_i]` indicates that you may perform the following operation **any** number of times:

* **Replace** a character `old_i` of `sub` with `new_i`.

Each character in `sub` **cannot** be replaced more than once.

Return `true` if it is possible to make `sub` a substring of `s` by replacing zero or more characters according to `mappings`. Otherwise, return `false`.

A **substring** is a contiguous non-empty sequence of characters within a string.

**Example 1:**
```
Input: nums = [1,2,4,6], operations = [[1,3],[4,7],[6,1]]
Output: [3,2,7,1]
Explanation: We perform the following operations on nums:
- Replace the number 1 with 3. nums becomes [3,2,4,6].
- Replace the number 4 with 7. nums becomes [3,2,7,6].
- Replace the number 6 with 1. nums becomes [3,2,7,1].
We return the final array [3,2,7,1].
```
**Constraints:**

**Constraints:**

* `n == nums.length`
* `m == operations.length`
* `1 <= n, m <= 10^5`
* All the values of `nums` are **distinct**.
* `operations[i].length == 2`
* `1 <= nums[i], operations[i][0], operations[i][1] <= 10^6`
* `operations[i][0]` will exist in `nums` when applying the `i`<sup>th</sup> operation.
* `operations[i][1]` will not exist in `nums` when applying the `i`<sup>th</sup> operation.



## Solution Intuition

From the problem description, we know that all numbers in `nums` remain unique after each operation, so we can maintain a hash map mapping each current number to its index. For each `[old, new]` operation, we look up `old`'s index in $O(1)$ time, update `nums` at that index to `new`, and update the hash map accordingly.

