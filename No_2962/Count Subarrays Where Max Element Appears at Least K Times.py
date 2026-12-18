class Solution:
    def countSubarrays(self, nums: List[int], k: int) -> int:
        mx = max(nums)
        ans = left = cnt = 0
        for x in nums:
            if x == mx:
                cnt += 1
            # Shrink until the window has fewer than k max elements
            while cnt == k:
                if nums[left] == mx:
                    cnt -= 1
                left += 1
            # Every start in [0, left) gives a valid subarray ending here
            ans += left
        return ans