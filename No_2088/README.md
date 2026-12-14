Problem Number: 2088. Count Fertile Pyramids in a Land

Difficulty: `Hard`

## Problem Description

A farmer has a **rectangular grid** of land with `m` rows and `n` columns that can be divided into unit cells. Each cell is either **fertile** (represented by a `1`) or **barren** (represented by a `0`). All cells outside the grid are considered barren.

A **pyramidal plot** of land can be defined as a set of cells with the following criteria:

1. The number of cells in the set has to be **greater than** `1` and all cells must be **fertile**.
2. The **apex** of a pyramid is the **topmost** cell of the pyramid. The **height** of a pyramid is the number of rows it covers. Let `(r, c)` be the apex of the pyramid, and its height be `h`. Then, the plot comprises of cells `(i, j)` where `r <= i <= r + h - 1` **and** `c - (i - r) <= j <= c + (i - r)`.

An **inverse pyramidal plot** of land can be defined as a set of cells with similar criteria:

1. The number of cells in the set has to be **greater than** `1` and all cells must be **fertile**.
2. The **apex** of an inverse pyramid is the **bottommost** cell of the inverse pyramid. The **height** of an inverse pyramid is the number of rows it covers. Let `(r, c)` be the apex of the pyramid, and its height be `h`. Then, the plot comprises of cells `(i, j)` where `r - h + 1 <= i <= r` **and** `c - (r - i) <= j <= c + (r - i)`.

Some examples of valid and invalid pyramidal (and inverse pyramidal) plots are shown below. Black cells indicate fertile cells.

![圖片](https://hackmd.io/_uploads/HkcoSDpl7g.png)

Given a **0-indexed** `m x n` binary matrix `grid` representing the farmland, return the **total number** of pyramidal and inverse pyramidal plots that can be found in `grid`.

**Example:**
![圖片](https://hackmd.io/_uploads/HyTaBPTx7x.png)
```
Input: grid = [[1,1,1,1,0],[1,1,1,1,1],[1,1,1,1,1],[0,1,0,0,1]]
Output: 13
Explanation: There are 7 pyramidal plots, 3 of which are shown in the 2nd and 3rd figures.
There are 6 inverse pyramidal plots, 2 of which are shown in the last figure.
The total number of plots is 7 + 6 = 13.
```

**Constraints:**

- `m == grid.length`
- `n == grid[i].length`
- `1 <= m, n <= 1000`
- `1 <= m * n <= 10^5`
- `grid[i][j]` is either `0` or `1`.

## Solution Intuition

### Key Observation
A pyramid with apex `(r, c)` and height `h` has its base's **right end** at `(r + h - 1, c + h - 1)`.
So every pyramid is uniquely identified by **(base right end, height)**. For each cell, we count how many valid heights end there.

### Variables
- `run`: length of consecutive `1`s in the current row ending at column `j`.
  A base of width `2h - 1` ending at `j` needs `run >= 2h - 1`, i.e. `h <= (run + 1) // 2`.
- `cur[j]`: the **maximum height** of a pyramid whose base's right end is the current cell (current row, column `j`).
- `prev`: the `cur` array of the previous row.
- `up`: `prev[j - 1]`, the max height whose base ends at the upper-left neighbor (`0` if out of bounds).
- `res`: the running count of pyramids.

### Recurrence
Removing the bottom row of a height-`h` pyramid leaves a height-`(h - 1)` pyramid with the same apex, whose base ends at the upper-left neighbor. Hence:

```
cur[j] = min(up + 1, (run + 1) // 2)
```

If the cell is `0`, then `run = 0`, so `cur[j] = 0` automatically.

Valid heights are monotonic (if `h` works, so does `h - 1`), so heights `1..cur[j]` are all valid. Since a plot needs more than one cell (`h >= 2`), we add `cur[j] - 1` to `res`.

### Inverse Pyramids
Flipping the grid vertically turns inverse pyramids into normal ones, so the answer is `count(grid) + count(grid[::-1])`.
