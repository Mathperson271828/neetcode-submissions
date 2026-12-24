import heapq

class MedianFinder:

    def __init__(self):
        self.large = []
        self.small = []
        self.median = [100001]

    def addNum(self, num: int) -> None:
        if self.median[0] == 100001:
            self.median = [num]
        else:
            if len(self.median) == 1:
                if num >= self.median[0]:
                    if not self.large:
                        self.median.append(num)
                    else:
                        heapq.heappush(self.large, num)
                        curr = heapq.heappop(self.large)
                        self.median.append(curr)
                elif num < self.median[0]:
                    if not self.small:
                        large = self.median.pop(0)
                        self.median.append(num)
                        self.median.append(large)
                    else:
                        heapq.heappush(self.small, -1 * num)
                        curr = -1 * heapq.heappop(self.small)
                        large = self.median.pop(0)
                        self.median.append(curr)
                        self.median.append(large)
            else:
                if num >= self.median[1]:
                    heapq.heappush(self.large, num)
                    heapq.heappush(self.small, -1 * self.median[0])
                    self.median = [self.median[1]]
                elif num <= self.median[0]:
                    heapq.heappush(self.small, -1 * num)
                    heapq.heappush(self.large, self.median[1])
                    self.median = [self.median[0]]
                else:
                    heapq.heappush(self.large, self.median[1])
                    heapq.heappush(self.small, -1 * self.median[0])
                    self.median.pop(0)
                    self.median.pop(0)
                    self.median = [num]

    def findMedian(self) -> float:
        if len(self.median) == 1:
            return self.median[0]
        else:
            return (self.median[0] + self.median[1])/2.0
        