import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        priority_queue = []
        for stone in stones:
            heapq.heappush(priority_queue, -1 * stone)
        while len(priority_queue) > 1:
            print(priority_queue)
            Largest = priority_queue[0]
            heapq.heappop(priority_queue)
            Second = priority_queue[0]
            heapq.heappop(priority_queue)
            if Largest-Second < 0:
                heapq.heappush(priority_queue, Largest-Second)
        if len(priority_queue) == 0:
            return 0
        else:
            return -1 * priority_queue[0]