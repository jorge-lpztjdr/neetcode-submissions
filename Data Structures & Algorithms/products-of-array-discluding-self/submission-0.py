class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        
        n = len(nums)
        p = [1] * n
        s = [1] * n
        res = []

        # Recorrerlo de inicio a final
        for i in range(n):
            if i > 0:
                p[i] = p[i - 1] * nums[i-1] 

        # Recorrerlo de final a inicio
        for i in range(n - 1, -1, -1):
            if i < n - 1:
                s[i] = s[i + 1] * nums[i + 1]

        # Devolver el resultado haciendo los productos 
        for i in range(n):
            res.append(p[i] * s[i])

        return res