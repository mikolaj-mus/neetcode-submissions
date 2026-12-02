class Solution:
    def missingNumber(self, nums: List[int]) -> int:
        n = len(nums)
        for i, x in enumerate(nums):
            n ^= x ^ i

        return n
