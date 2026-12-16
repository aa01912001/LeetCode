Problem Number: 3738. Longest Non-Decreasing Subarray After Replacing at Most One Element

Difficulty: `Medium`

## Problem Description

You are given an integer array `nums`.

You are allowed to replace **at most** one element in the array with any other integer value of your choice.

Return the length of the **longest non-decreasing** **subarray** that can be obtained after performing at most one replacement.

An array is said to be **non-decreasing** if each element is greater than or equal to its previous one (if it exists).

**Example:**
```
Input: nums = [1,2,3,1,2]

Output: 4

Explanation:

Replacing nums[3] = 1 with 3 gives the array [1, 2, 3, 3, 2].

The longest non-decreasing subarray is [1, 2, 3, 3], which has a length of 4.
```

**Constraints:**

- `1 <= nums.length <= 10^5`
- `-10^9 <= nums[i] <= 10^9`

## Solution Intuition

We can use a dynamic programming strategy to calculate the length of the longest non-decreasing subarray ending at or starting from each index `i`.

- `dp_l[i]`: the length of the longest non-decreasing subarray **ending** at index `i`.
  If `nums[i] >= nums[i-1]`, then `dp_l[i] = dp_l[i-1] + 1`; otherwise it is `1`.
- `dp_r[i]`: the length of the longest non-decreasing subarray **starting** at index `i`.
  If `nums[i] <= nums[i+1]`, then `dp_r[i] = dp_r[i+1] + 1`; otherwise it is `1`.

Then we try replacing each index `i`:

- `left = dp_l[i-1]`: the non-decreasing part just before `i`.
- `right = dp_r[i+1]`: the non-decreasing part just after `i`.
- **Extend one side:** `nums[i]` can always be set to a value that extends either side, giving `left + 1` or `right + 1`.
- **Connect both sides:** if `nums[i-1] <= nums[i+1]`, we can set `nums[i]` to any value between them, giving `left + 1 + right`.

The answer is the largest of these values. It starts from `max(dp_l)`, which covers the case with no replacement, and is capped at `n` with `min(ans, n)`.

**Time:** `O(n)`  **Space:** `O(n)`