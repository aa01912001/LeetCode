class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        num_to_index = {num : i for i, num in enumerate(nums)}

        for old, new in operations:
            nums[num_to_index[old]] = new
            num_to_index[new] = num_to_index[old]

        return nums
