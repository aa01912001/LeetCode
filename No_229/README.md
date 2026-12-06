Problem Number: 229. Majority Element II

Difficulty: `Medium`

## Problem Description

Given an integer array of size `n`, find all elements that appear more than `⌊ n / 3 ⌋` times.

**Example 1:**
```
Input: nums = [3,2,3]
Output: [3]
```
**Constraints:**

- `1 <= nums.length <= 5 * 10^4`
- `-10^9 <= nums[i] <= 10^9`


**Follow up**: Could you solve the problem in linear time and in `O(1)` space?

## Solution Intuition

We can sort the array and iterate through it from the beginning, checking whether the current number has appeared more than `len(nums) // 3` times. Once a number crosses that threshold, we add it to the result and skip any remaining duplicates of it.