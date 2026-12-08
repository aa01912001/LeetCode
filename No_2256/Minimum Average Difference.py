class Solution:
	def minimumAverageDifference(self, nums: list[int]) -> int:
		n = len(nums)
		total = sum(nums)
		prefix_sum = 0
		min_diff = float('inf')
		ans = 0

		for i, num in enumerate(nums):
			prefix_sum += num
			left_avg = prefix_sum // (i + 1)

			right_count = n - i - 1
			right_avg = (total - prefix_sum) // right_count if right_count > 0 else 0

			diff = abs(left_avg - right_avg)
			if diff < min_diff:
				min_diff = diff
				ans = i

		return ans