class Solution:
    def countPyramids(self, grid: list[list[int]]) -> int:
        m, n = len(grid), len(grid[0])

        def count(rows):
            res = 0
            prev = [0] * n
            for row in rows:
                cur = [0] * n
                run = 0
                for j in range(n):
                    run = run + 1 if row[j] else 0
                    up = prev[j-1] if j > 0 else 0
                    cur[j] = min(up + 1, (run + 1) // 2)
                    res += max(cur[j] - 1, 0)
                prev = cur
            return res

        return count(grid) + count(grid[::-1])