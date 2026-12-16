class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 2:
            return n

        dp_l = [1] * n
        for i in range(1, n):
            if nums[i] >= nums[i-1]:
                dp_l[i] = dp_l[i-1] + 1

        dp_r = [1] * n
        for i in range(n - 2, -1, -1):
            if nums[i] <= nums[i + 1]:
                dp_r[i] = dp_r[i+1] + 1

        ans = max(dp_l)
        for i in range(n):
            left = dp_l[i-1] if i > 0 else 0
            right = dp_r[i+1] if i < n - 1 else 0
            ans = max(ans, left + 1, right + 1)
            if 0 < i < n - 1 and nums[i-1] <= nums[i+1]:
                ans = max(ans, left + 1 + right)
        return min(ans, n)