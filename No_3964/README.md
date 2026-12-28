Problem Number: 3964. Minimum Lights to Illuminate a Road

Difficulty: `Medium`

## Problem Description

You are given an integer array `lights` of length `n`, representing positions `0` through `n - 1` on a road.

For each position `i`:

- If `lights[i] = v`, where `v > 0`, there is a working bulb at position `i` that **illuminates** every position from `max(0, i - v)` to `min(n - 1, i + v)`, inclusive.
- If `lights[i] = 0`, there is no working bulb at position `i`.

A position is **visible** if it is illuminated by **at least** one working bulb.

You may install **additional** bulbs at **any** positions. Each additional bulb installed at position `j` **illuminates** positions from `max(0, j - 1)` to `min(n - 1, j + 1)`, inclusive.

Return the minimum number of additional bulbs required to make **every** position on the road visible.

**Example:**
```
Input: lights = [0,0,0,0]

Output: 2

Explanation:

One optimal placement is:

    Install an additional bulb at position 1, illuminating positions [0, 1, 2].
    Install an additional bulb at position 3, illuminating positions [2, 3].

Therefore, the minimum number of additional bulbs required is 2.
```

**Constraints:**

- `1 <= n == lights.length <= 10^5`
- `0 <= lights[i] <= n`

## Solution Intuition

First, find which positions are already lit, using a difference array to mark each bulb's range.

Then scan from left to right. At the first dark position, place a new bulb one step to its right, since that lights the dark position and reaches as far right as possible. Skip those three positions and continue.

**Time:** `O(n)`  **Space:** `O(n)`