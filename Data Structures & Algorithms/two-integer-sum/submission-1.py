class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        
        d = {}

        for i,x in enumerate(nums):

            dif = target - x

            if dif in d:
                return [d[dif], i]
            
            d[x] = i

