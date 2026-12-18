class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        priority_queue = []
        for i, num in enumerate(nums):
            if i < k: 
                heapq.heappush(priority_queue, num)
            else:
                if num > priority_queue[0]:
                    heapq.heappush(priority_queue, num)
                    heapq.heappop(priority_queue)             
        self.nums = priority_queue

    def add(self, val: int) -> int:
        if self.k == len(self.nums):
            if val > self.nums[0]:
                heapq.heappush(self.nums, val)
                heapq.heappop(self.nums)
            return self.nums[0]
        else:
            heapq.heappush(self.nums, val)
            return self.nums[0]