class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        res = []

        def dfs(total, target, current, i):

            if total == target:
                res.append(current.copy())
                return
            
            if total > target or i >= len(nums):
                return

            current.append(nums[i])
            dfs(total + nums[i], target, current, i)
            current.pop()
            dfs(total, target, current, i + 1)

        dfs(0, target, [], 0)

        return res
