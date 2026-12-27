class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        
        n = len(nums)
        nums.sort()
        res = []
        
        for i, a in enumerate(nums):
            
            # Evitamos pasar por los repetidos 
            if i > 0 and a == nums[i - 1]:
                continue
             
            l = i + 1  # Solo hace falta ver los de la derecha para evitar repetidos
            r = n - 1
        
            while l < r:

                three_sum = a + nums[l] + nums[r]

                if three_sum > 0:
                    r -= 1

                elif three_sum < 0:
                    l += 1

                else:
                    res.append([a, nums[l], nums[r]])
                    # Para evitar repetidos, basta con que evitemos valores duplicados para uno de los 
                        # punteros, elegimos l
                    l += 1
                    while nums[l] == nums[l - 1] and l < r:
                        l += 1
        return res
                