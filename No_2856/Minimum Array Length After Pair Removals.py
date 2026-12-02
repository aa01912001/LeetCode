class Solution:
    def minLengthAfterRemovals(self, nums: List[int]) -> int:
        ans = n = len(nums)
        d = int(n / 2 + 0.5)
        for i in range(n // 2):
            if nums[i+d] != nums[i]:
                ans -= 2

        return ans