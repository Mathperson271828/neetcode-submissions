import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        priority_queue = []
        for i, point in enumerate(points):
            val = -1 * (point[0] * point[0] + point[1] * point[1])
            if i < k: 
                heapq.heappush(priority_queue, (val, [point[0], point[1]]))
            else:
                if val > priority_queue[0][0]:
                    heapq.heappush(priority_queue, (val, [point[0], point[1]]))
                    heapq.heappop(priority_queue)

        return [priority_queue[i][1] for i in range(k)]

