class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        dp = [0] * len(nums)
        dp[0] = 1
        for i in range(1, len(nums)):
            val = 0
            for j in range(i, -1, -1):
                if nums[j] < nums[i]:
                    val = max(val, dp[j])
            dp[i] = 1 + val

        return max(dp)
        