class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1

        # covered[i]: number of working bulbs that light position i
        covered = list(accumulate(diff))

        ans = i = 0
        while i < n:
            if covered[i]:
                i += 1
            else:
                # A bulb at i + 1 lights i, i + 1 and i + 2
                ans += 1
                i += 3
        return ans