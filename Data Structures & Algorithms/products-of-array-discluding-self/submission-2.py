class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        n = len(nums)
        res = [1] * n
        aux = 1

        # Primera pasada : Guardar los prefijos en res
        for i in range(1, n):
            aux *= nums[i-1]
            res[i] = aux

        # Restablecemos la variable auxiliar
        aux = 1

        # Segunda pasada : Multiplicar por los sufijos en res
        for i in range(n - 2, -1, -1):
            aux *= nums[i+1]
            res[i] *= aux

        return res