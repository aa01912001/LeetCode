class Solution:
	def majorityElement(self, nums: List[int]) -> List[int]:
		threshold = len(nums) // 3
		nums.sort()

		result = []
		prev = None
		streak = 0

		for num in nums:
			if result and num == result[-1]:
				continue

			if num == prev:
				streak += 1
			else:
				prev = num
				streak = 1

			if streak > threshold:
				result.append(num)

		return result