class Solution:
    def secondHighest(self, s: str) -> int:
        digits = sorted({int(c) for c in s if c.isdigit()}, reverse=True)
        return digits[1] if len(digits) > 1 else -1