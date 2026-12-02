Problem Number: 2856. Minimum Array Length After Pair Removals

Difficulty: `Medium`

## Problem Description

Given an integer array `num` sorted in non-decreasing order.

You can perform the following operation any number of times:

* Choose **two** indices, `i` and `j`, where `nums[i] < nums[j]`.
* Then, remove the elements at indices `i` and `j` from `nums`. The remaining elements retain their original order, and the array is re-indexed.

Return the **minimum** length of `nums` after applying the operation zero or more times.

**Example 1:**
```
Input: nums = [1,1,2,2,3,3]
Output: 0
```
**Constraints:**

- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^9`
- `nums` is sorted in **non-decreasing** order.

## Solution Intuition

Because the array is sorted, the optimal greedy strategy is to pair each element in the first half with an element at a fixed offset $d = \lceil n / 2 \rceil$ in the second half. This maximizes the chance that the two elements have different values—and if `nums[i]` differs from `nums[i + d]`, `nums[i]` must be strictly smaller, meaning we can safely remove the pair and reduce the array length by 2.