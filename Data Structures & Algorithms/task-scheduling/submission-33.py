class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        heap = [-c for c in Counter(tasks).values()]
        heapq.heapify(heap)
        time = 0

        q = deque()
        while heap or q:
            time += 1
            if heap:
                cnt = heapq.heappop(heap) + 1  # e.g. -3 -> -2, one done
                if cnt:
                    q.append((cnt, time + n))
            if q and q[0][1] == time:
                heapq.heappush(heap, q.popleft()[0])
        return time


            