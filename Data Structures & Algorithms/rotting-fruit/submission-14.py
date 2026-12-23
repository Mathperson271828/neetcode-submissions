from collections import deque

class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        everything = set()
        s = set()
        queue = deque()
        for i, row in enumerate(grid):
            for j, fruit in enumerate(row):
                if fruit == 2:
                    queue.append((i, j, 0))
                if fruit == 1 or fruit == 2:
                    everything.add((i, j))
                if fruit == 2:
                    s.add((i, j))
        m = len(grid)
        n = len(grid[0])
        ans = -1
        while queue:
            curr = queue.popleft()
            ans = curr[2]
            n1 = (-1, -1, -1)
            n2 = (-1, -1, -1)
            n3 = (-1, -1, -1)
            n4 = (-1, -1, -1)
            if (curr[0] != m-1) and (grid[curr[0]+1][curr[1]] == 1) and ((curr[0]+1, curr[1]) not in s):
                n1 = (curr[0]+1, curr[1], curr[2]+1)
                s.add((curr[0]+1, curr[1]))
            if (curr[0] != 0) and (grid[curr[0]-1][curr[1]] == 1) and ((curr[0]-1, curr[1]) not in s):
                n2 = (curr[0]-1, curr[1], curr[2]+1)
                s.add((curr[0]-1, curr[1]))
            if (curr[1] != n-1) and (grid[curr[0]][curr[1]+1] == 1) and ((curr[0], curr[1]+1) not in s):
                n3 = (curr[0], curr[1]+1, curr[2]+1)
                s.add((curr[0], curr[1]+1))
            if (curr[1] != 0) and (grid[curr[0]][curr[1]-1] == 1) and ((curr[0], curr[1]-1) not in s):
                n4 = (curr[0], curr[1]-1, curr[2]+1)
                s.add((curr[0], curr[1]-1))

            if n1 != (-1, -1, -1):
                queue.append(n1)
            if n2 != (-1, -1, -1):
                queue.append(n2)
            if n3 != (-1, -1, -1):
                queue.append(n3)
            if n4 != (-1, -1, -1):
                queue.append(n4)

        if everything != s:
            ans = -1
        elif not everything:
            ans = 0

        return ans
