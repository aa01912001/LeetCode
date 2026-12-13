class Solution:
	def replaceDigits(self, s: str) -> str:
		def shift(c: str, x: int) -> str:
			return chr(ord(c) + x)

		n = len(s)
		chars = []

		for i in range(0, n, 2):
			chars.append(s[i])
			if i + 1 < n:
				chars.append(shift(s[i], int(s[i + 1])))

		return ''.join(chars)
