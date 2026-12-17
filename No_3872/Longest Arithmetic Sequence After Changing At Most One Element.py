class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        if n <= 3:
            return n

        # dp_l[i]: length of the arithmetic run ending at i (its difference is nums[i] - nums[i-1])
        dp_l = [1] * n
        dp_l[1] = 2
        for i in range(2, n):
            if nums[i] - nums[i-1] == nums[i-1] - nums[i-2]:
                dp_l[i] = dp_l[i-1] + 1
            else:
                dp_l[i] = 2

        # dp_r[i]: length of the arithmetic run starting at i (its difference is nums[i+1] - nums[i])
        dp_r = [1] * n
        dp_r[n-2] = 2
        for i in range(n - 3, -1, -1):
            if nums[i+1] - nums[i] == nums[i+2] - nums[i+1]:
                dp_r[i] = dp_r[i+1] + 1
            else:
                dp_r[i] = 2

        ans = 2
        for i in range(n):
            # Replace nums[i] to extend only one side
            if i > 0:
                ans = max(ans, dp_l[i-1] + 1)
            if i < n - 1:
                ans = max(ans, dp_r[i+1] + 1)

            # Replace nums[i] to join the left and right runs
            if 0 < i < n - 1:
                d = nums[i+1] - nums[i-1]
                if d % 2 == 0:
                    h = d // 2  # the difference the new nums[i] creates on both sides
                    # Use the whole run on a side only if its difference equals h; otherwise just its one neighbor
                    left = dp_l[i-1] if i >= 2 and nums[i-1] - nums[i-2] == h else 1
                    right = dp_r[i+1] if i + 2 < n and nums[i+2] - nums[i+1] == h else 1
                    ans = max(ans, left + 1 + right)

        return ans