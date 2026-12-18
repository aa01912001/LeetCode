Problem Number: 2962. Count Subarrays Where Max Element Appears at Least K Times

Difficulty: `Medium`

## Problem Description

You are given an integer array `nums` and a **positive** integer `k`.

Return *the number of subarrays where the **maximum** element of* `nums` *appears **at least*** `k` *times in that subarray.*

A **subarray** is a contiguous sequence of elements within an array.

**Example:**
```
Input: nums = [1,3,2,3,3], k = 2
Output: 6
Explanation: The subarrays that contain the element 3 at least 2 times are: [1,3,2,3], [1,3,2,3,3], [3,2,3], [3,2,3,3], [2,3,3] and [3,3].
```

**Constraints:**

- `1 <= nums.length <= 10^5`
- `1 <= nums[i] <= 10^6`
- `1 <= k <= 10^5`

## Solution Intuition

Let `mx = max(nums)`. Slide a window and keep `cnt`, the number of times `mx` appears in it.

- For each new element, increase `cnt` if it equals `mx`.
- While `cnt == k`, move `left` right, decreasing `cnt` whenever `nums[left]` leaves as `mx`.
- After shrinking, the window has fewer than `k` copies of `mx`, so every start in `[0, left)` gives a valid subarray ending here. Add `left` to `ans`.

**Time:** `O(n)`  **Space:** `O(1)`