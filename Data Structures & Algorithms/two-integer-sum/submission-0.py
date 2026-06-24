class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        m = {}
        for idx, num in enumerate(nums):
            c = target - num
            if num in m:
                return [m[num], idx]
            else:
                m[c] = idx

        return []