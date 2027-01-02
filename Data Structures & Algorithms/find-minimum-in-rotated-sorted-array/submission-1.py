class Solution:
    def findMin(self, nums: List[int]) -> int:
        
        l = 0
        r = len(nums) - 1

        # Ir guardando el minimo
        res = nums[0]

        while l <= r:

            # Already sorted array
            if nums[l] < nums[r]:
                res = min(res, nums[l])
                break
            
            m = l + (r - l)//2
            # Potentially update the result
            res = min(res, nums[m])

            # See if we have to search to the left or to the right
            if nums[m] >= nums[l]:
                l = m + 1
            else:
                r = m - 1

        return res