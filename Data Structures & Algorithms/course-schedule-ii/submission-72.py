from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ans = []

        lead_to = {}
        num_pre = {}
        for pair in prerequisites:
            if pair[0] not in num_pre:
                num_pre[pair[0]] = 1
            else:
                num_pre[pair[0]] += 1
            if pair[1] not in lead_to:
                lead_to[pair[1]] = [pair[0]]
            else:
                lead_to[pair[1]].append(pair[0])
        
        d = deque()

        for i in range(numCourses):
            if i not in num_pre:
                d.appendleft(i)
        
        while d:
            curr = d.popleft()
            ans.append(curr)
            if curr in lead_to:
                for course in lead_to[curr]:
                    num_pre[course] -= 1
                    if num_pre[course] == 0:
                        d.appendleft(course)
        
        if len(ans) != numCourses:
            return []
        else:
            return ans
