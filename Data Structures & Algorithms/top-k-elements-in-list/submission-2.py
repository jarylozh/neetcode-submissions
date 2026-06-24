from collections import defaultdict
class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        m = defaultdict(int)
        for num in nums:
            m[num] += 1

        sorted_m = sorted(list(m.items()), key=lambda item:item[1])
        return [tup[0] for tup in sorted_m[-k:]]