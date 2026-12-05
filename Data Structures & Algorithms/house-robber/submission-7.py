class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        prev, cur = 0, 0

        for num in nums:
            prev, cur = cur, max(cur, prev + num)

        return cur