# LC 347. Top K Frequent Elements
# https://leetcode.com/problems/top-k-frequent-elements/

from collections import Counter
from typing import List


class Solution:
    # Pattern: Hash Map (template 1) + Bucket Sort -- O(n) time / O(n) space
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = Counter(nums)
        # buckets[f] = numbers that appear exactly f times (f is at most n)
        buckets = [[] for _ in range(len(nums) + 1)]
        for num, freq in count.items():
            buckets[freq].append(num)

        res = []
        for freq in range(len(buckets) - 1, 0, -1):  # high -> low frequency
            for num in buckets[freq]:
                res.append(num)
                if len(res) == k:
                    return res
        return res


if __name__ == "__main__":
    sol = Solution()
    assert sorted(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert sol.topKFrequent([1], 1) == [1]
    assert sorted(sol.topKFrequent([4, 4, 5, 5, 5, 6], 1)) == [5]
    print("all tests passed")
