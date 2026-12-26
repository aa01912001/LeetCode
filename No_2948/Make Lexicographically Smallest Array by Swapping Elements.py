class Solution:
    def lexicographicallySmallestArray(self, nums: List[int], limit: int) -> List[int]:
        n = len(nums)
        ans = [0] * n
        # Indices ordered by their values
        order = sorted(range(n), key=lambda i: nums[i])

        start = 0
        for end in range(1, n + 1):
            # Close the group at the end of the array or when the gap is too large
            if end == n or nums[order[end]] - nums[order[end - 1]] > limit:
                group = order[start:end]
                # Smallest value goes to the smallest index
                for pos, src in zip(sorted(group), group):
                    ans[pos] = nums[src]
                start = end

        return ans