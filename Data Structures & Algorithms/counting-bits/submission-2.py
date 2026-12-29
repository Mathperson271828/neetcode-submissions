class Solution:
    def countBits(self, n: int) -> List[int]:
        ans = []
        ans.append(0)
        for i in range(n):
            val = i+1
            curr = 0
            while (val > 0):
                curr += (val & 1)
                val = val >> 1
            ans.append(curr)

        return ans