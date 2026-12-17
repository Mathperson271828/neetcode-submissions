from collections import deque

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        ans = []

        my_postrequisites = {}
        num_prerequisites = {}
        for i in range(numCourses):
            my_postrequisites[i] = []
            num_prerequisites[i] = 0
        for ele in prerequisites:
            my_postrequisites[ele[1]].append(ele[0])
            num_prerequisites[ele[0]] += 1
        
        q = deque(i for i in range(numCourses) if num_prerequisites[i] == 0)

        while q:
            initial = q.popleft()
            ans.append(initial)
            for i in my_postrequisites[initial]:
                num_prerequisites[i] -= 1
                if num_prerequisites[i] == 0:
                    q.append(i)


        if len(ans) == numCourses:
            return ans
        else:
            return []

            