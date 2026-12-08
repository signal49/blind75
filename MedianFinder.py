# LC 295. Find Median from Data Stream
# https://leetcode.com/problems/find-median-from-data-stream/

import heapq


class MedianFinder:
    # Pattern: Two Heaps (template 9) -- addNum O(log n) / findMedian O(1)
    def __init__(self):
        self.small = []  # lower half, max-heap via negated values
        self.large = []  # upper half, min-heap

    def addNum(self, num: int) -> None:
        heapq.heappush(self.small, -num)
        # keep every value in small <= every value in large
        if self.small and self.large and (-self.small[0] > self.large[0]):
            heapq.heappush(self.large, -heapq.heappop(self.small))
        # keep sizes within 1 of each other
        if len(self.small) > len(self.large) + 1:
            heapq.heappush(self.large, -heapq.heappop(self.small))
        if len(self.large) > len(self.small) + 1:
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        if len(self.large) > len(self.small):
            return float(self.large[0])
        return (-self.small[0] + self.large[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    mf.addNum(1)
    mf.addNum(2)
    assert mf.findMedian() == 1.5
    mf.addNum(3)
    assert mf.findMedian() == 2.0

    import random, statistics
    mf, seen = MedianFinder(), []
    for _ in range(500):
        x = random.randint(-1000, 1000)
        mf.addNum(x)
        seen.append(x)
        assert mf.findMedian() == statistics.median(seen)
    print("all tests passed")
