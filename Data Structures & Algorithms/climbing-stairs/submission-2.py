class Solution:
    def climbStairs(self, n: int) -> int:
        left, right = 1, 1

        for _ in range(n):
            left, right = right, left + right
        
        return left
