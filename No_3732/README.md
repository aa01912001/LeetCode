Problem Number: 3732. Maximum Product of Three Elements After One Replacement

Difficulty: `Medium`

## Problem Description

You are given an integer array `nums`.

You **must** replace **exactly one** element in the array with **any** integer value in the range `[-10^5, 10^5]` (inclusive).

After performing this single replacement, determine the **maximum possible product** of **any three** elements at **distinct indices** from the modified array.

Return an integer denoting the **maximum product** achievable.

**Example 1:**
```
Input: nums = [-5,7,0]

Output: 3500000

Explanation:

Replacing 0 with -10^5 gives the array [-5, 7, -10^5], which has a product (-5) * 7 * (-10^5) = 3500000. The maximum product is 3500000.
```

**Constraints:**

- `3 <= nums.length <= 10^5`
- `-105 <= nums[i] <= 10^5`



## Solution Intuition

The maximum product is the product of the two largest absolute values in `nums` and `100,000`, since we can choose the sign of the replaced element (`10^5` or `-10^5`) to ensure the final product is non-negative.

