class Solution:
    def rob(self, nums: List[int]) -> int:
        return max(nums[0], self.houseRobber(nums[1:]), 
        self.houseRobber(nums[:-1]))

    def houseRobber(self, nums):
        prev, cur = 0, 0
        for num in nums:
            prev, cur = cur, max(cur, prev + num)

        return cur