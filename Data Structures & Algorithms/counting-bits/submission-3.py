class Solution:
    def countBits(self, n: int) -> List[int]:
        offset = 0
        power = 0
        res = [0] * (n+1)
        for i in range(1, n+1):
            if pow(2, power) == i:
                res[i] = 1
                offset = pow(2, power)
                power += 1
            else:
                res[i] = 1 + res[i - offset]
        return res
            