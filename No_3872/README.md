Problem Number: 3872. Longest Arithmetic Sequence After Changing At Most One Element

Difficulty: `Medium`

## Problem Description

You are given an integer array `nums`.

A **subarray** is **arithmetic** if the difference between consecutive elements in the subarray is constant.

You can replace **at most one** element in `nums` with any **integer**. Then, you select an arithmetic subarray from `nums`.

Return an integer denoting the **maximum** length of the arithmetic subarray you can select.

**Example:**
```
Input: nums = [9,7,5,10,1]

Output: 5

Explanation:

    Replace nums[3] = 10 with 3. The array becomes [9, 7, 5, 3, 1].
    Select the subarray [9, 7, 5, 3, 1], which is arithmetic because consecutive elements have a common difference of -2.
```

**Constraints:**

- `4 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^5`

## Solution Intuition

- `dp_l[i]`: length of the arithmetic run **ending** at `i`. Its difference is `nums[i] - nums[i-1]`.
- `dp_r[i]`: length of the arithmetic run **starting** at `i`. Its difference is `nums[i+1] - nums[i]`.

Try replacing each `nums[i]`:

- **Extend one side:** `dp_l[i-1] + 1` or `dp_r[i+1] + 1`.
- **Join both sides:** if `d = nums[i+1] - nums[i-1]` is even, set the middle difference to `h = d // 2`.
  - `left = dp_l[i-1]` if its difference is `h`, else `1`.
  - `right = dp_r[i+1]` if its difference is `h`, else `1`.
  - Candidate: `left + 1 + right`.

The answer is the maximum candidate.

**Time:** `O(n)`  **Space:** `O(n)`