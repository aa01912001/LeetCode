class Solution:
    def countAlternatingSubarrays(self, nums: List[int]) -> int:
        ans = n = len(nums)
        streak = 0
        for i in range(n):
            if i and nums[i] != nums[i-1]:
                streak += 1
                ans += streak
            else:
                streak = 0
        
        return ans