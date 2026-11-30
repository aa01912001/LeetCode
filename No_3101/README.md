Problem Number: 3101. Count Alternating Subarrays

Difficulty: `Medium`

## Problem Description

You are given a binary array `nums`.

We call a subarray **alternating** if **no** two **adjacent** elements in the subarray have the **same** value.

Return *the number of alternating subarrays in* `nums`.

**Example 1:**
```
Input: nums = [0,1,1,1]

Output: 5

Explanation:

The following subarrays are alternating: [0], [1], [1], [1], and [0,1].
```
**Constraints:**

- `1 <= nums.length <= 10^5`
- `nums[i]` is either `0` or `1`.

## Solution Intuition

We track `streak`, the length of the longest alternating subarray ending at the current index. Whenever `nums[i] != nums[i - 1]`, `streak` increases by `1`; otherwise, it resets to `1`, and we add `streak` to `ans` at each step.