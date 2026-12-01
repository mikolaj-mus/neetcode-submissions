class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        res = []
        nums.sort()
        # [-4,-1,-1,0,1,2]
        for i in range(len(nums)):
            if nums[i] == nums[i-1] and i > 0:
                continue
            l, r = i + 1, len(nums) - 1
            while l < r:
                while nums[i] + nums[l] + nums[r] < 0 and l < r:
                    l += 1
                while nums[i] + nums[l] + nums[r] > 0 and l < r:
                    r -= 1
                if nums[i] + nums[l] + nums[r] == 0 and l < r:
                    res.append([nums[i], nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1
            
        return res
