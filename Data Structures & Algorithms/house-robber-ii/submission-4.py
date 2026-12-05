class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]
        return max(self.houseRobber(nums[1:]), 
        self.houseRobber(nums[:-1]))

    def houseRobber(self, nums):
        prev, cur = 0, 0
        for num in nums:
            prev, cur = cur, max(cur, prev + num)

        return cur