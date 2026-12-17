import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        priority_queue = []
        ans = -1
        for i, num in enumerate(nums):
            if i < k:
                heapq.heappush(priority_queue, (num, num))
            else:
                ans = priority_queue[0]
                if num > ans[0]:
                    heapq.heappush(priority_queue, (num, num))
                    heapq.heappop(priority_queue)
        
        return priority_queue[0][0]
                