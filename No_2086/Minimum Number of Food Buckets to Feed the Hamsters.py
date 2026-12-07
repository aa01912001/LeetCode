class Solution:
	def minimumBuckets(self, hamsters: str) -> int:
		n = len(hamsters)
		buckets = 0
		i = 0

		while i < n:
			if hamsters[i] == 'H':
				# Bucket at i + 1 feeds both i and i + 2, so skip ahead to i + 3
				if i + 1 < n and hamsters[i + 1] == '.':
					buckets += 1
					i += 3
					continue

				# Otherwise, place a bucket on the left if possible
				if i - 1 >= 0 and hamsters[i - 1] == '.':
					buckets += 1
				else:
					return -1

			i += 1

		return buckets