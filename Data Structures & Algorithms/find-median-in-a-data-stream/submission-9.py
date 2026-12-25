import heapq

class MedianFinder:

    def __init__(self):
        self.large = []
        self.small = []

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -1 * num)
        heapq.heappush(self.large, -1 * heapq.heappop(self.small))
        if len(self.small) + 1 < len(self.large):
            heapq.heappush(self.small, -1 * heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) == len(self.large):
            return (-1 * self.small[0] + self.large[0])/2.0
        return self.large[0]
        