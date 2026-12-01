class Solution:
	def smallestSubsequence(self, s: str) -> str:
		remaining_counts = Counter(s)
		seen = set()
		stack = []

		for char in s:
			remaining_counts[char] -= 1

			# Skip if char is already included in the current subsequence
			if char in seen:
				continue

			# Pop larger characters from the stack if they still appear later in s
			while stack and char < stack[-1] and remaining_counts[stack[-1]] > 0:
				seen.remove(stack.pop())

			stack.append(char)
			seen.add(char)

		return "".join(stack)