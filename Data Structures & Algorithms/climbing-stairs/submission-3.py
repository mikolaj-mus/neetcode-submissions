class Solution:
    def climbStairs(self, n: int) -> int:
        left, right = 1, 0

        for _ in range(n):
            left, right = left + right, left
        
        return left
