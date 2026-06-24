from collections import defaultdict
import heapq
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int)
        heap = []
        for num in nums:
            freq[num] += 1

        for key, count in freq.items():
            heapq.heappush(heap, (count, key))
        while len(heap) > k:
            heapq.heappop(heap)

        return sorted([t[1] for t in heap])

