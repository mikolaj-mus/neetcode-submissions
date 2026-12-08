class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        res = 0 if len(nums) == 0 else 1
        nSet = set(nums)

        for n in nSet:
            if n - 1 not in nSet:
                cur = 1
                while n + 1 in nSet:
                    n += 1
                    cur += 1
                res = max(res, cur)

        return res
