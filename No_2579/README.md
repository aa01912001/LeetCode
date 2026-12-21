Problem Number: 2579. Count Total Number of Colored Cells

Difficulty: `Medium`

## Problem Description

There exists an infinitely large two-dimensional grid of uncolored unit cells. You are given a positive integer `n`, indicating that you must do the following routine for `n` minutes:

- At the first minute, color **any** arbitrary unit cell blue.
- Every minute thereafter, color blue **every** uncolored cell that touches a blue cell.

Below is a pictorial representation of the state of the grid after minutes 1, 2, and 3.

![圖片](https://hackmd.io/_uploads/rkiq3SU-mg.png)

Return the number of **colored cells** at the end of `n` minutes.

**Example:**
```
Input: n = 1
Output: 1
Explanation: After 1 minute, there is only 1 blue cell, so we return 1.
```

**Constraints:**

- `1 <= n <= 10^5`

## Solution Intuition

The colored cells always form a diamond. At minute `k`, each of the diamond's 4 edges grows by `k - 1` new cells, so `4(k - 1)` cells are added.

Adding these up over `n` minutes:

```
1 + 4 · (0 + 1 + ... + (n - 1)) = 1 + 2n(n - 1)
```

**Time:** `O(1)`  **Space:** `O(1)`