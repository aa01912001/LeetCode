class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        m1 = m2 = -1
        for num in nums:
            abs_num = abs(num)
            if abs_num > m1:
                m2 = m1
                m1 = abs_num
            elif abs_num > m2:
                m2 = abs_num

        return m1 * m2 * 10**5