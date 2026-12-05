class Solution:
    def rob(self, nums: List[int]) -> int:
        if len(nums) == 1:
            return nums[0]

        rob1, rob2 = nums[0], nums[1]

        for num in nums[2:]:
            temp = rob1
            rob1 = max(rob1, rob2)
            rob2 = max(rob2, temp + num)

        return max(rob1, rob2)