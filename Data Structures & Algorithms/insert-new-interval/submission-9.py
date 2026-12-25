class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        a, b = newInterval
        i = 0
        n = len(intervals)
        ans = []

        while i < n and intervals[i][1] < a:
            ans.append(intervals[i])
            i += 1
        
        while i < n and intervals[i][0] <= b:
            a = min(intervals[i][0], a)
            b = max(intervals[i][1], b)
            i += 1
        
        ans.append([a, b])
        ans.extend(intervals[i:])

        return ans
