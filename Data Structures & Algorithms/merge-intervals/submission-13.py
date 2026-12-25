class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        ans = []

        intervals.sort(key = lambda x : x[0])
        n = len(intervals)

        l = intervals[0][0]
        r = intervals[0][1]

        i = 0
        while i < n-1:
            if r >= intervals[i+1][0]:
                r = max(r, intervals[i+1][1])
            else:
                ans.append([l, r])
                l = intervals[i+1][0]
                r = intervals[i+1][1]
            i += 1

        ans.append([l, r])

        return ans
        