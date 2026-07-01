class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prod = 1
        idx = -1
        
        for i, num in enumerate(nums):
            n = num
            if n == 0 and idx == -1:
                idx = i
                n = 1
            prod *= n

        arr = []
        for i, num in enumerate(nums):
            if idx == -1:
                arr.append(int(prod/num))
            elif idx == i:
                arr.append(prod)
            else:
                arr.append(0)
           
        return arr
                
