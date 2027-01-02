class Solution:
    def hammingWeight(self, n: int) -> int:
        MAX = 0xffffffff

        n &= MAX
        
        ans = 0
        for i in range(32):
            if (1 & (n >> i) == 1):
                ans += 1
        return ans