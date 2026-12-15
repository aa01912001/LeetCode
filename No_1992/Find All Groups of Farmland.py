class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        m, n = len(land), len(land[0])
        ans = []
        for i in range(m):
            for j in range(n):
                if land[i][j] and (i == 0 or not land[i-1][j]) and (j == 0 or not land[i][j-1]):
                    r2, c2 = i, j
                    while r2 + 1 < m and land[r2 + 1][j]:
                        r2 += 1
                    while c2 + 1 < n and land[i][c2 + 1]:
                        c2 += 1
                    ans.append([i, j, r2, c2])
        return ans
        