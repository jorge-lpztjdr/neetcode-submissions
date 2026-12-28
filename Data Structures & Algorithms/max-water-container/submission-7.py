class Solution:
    def maxArea(self, heights: List[int]) -> int:
        
        n = len(heights)
        l = 0
        r = n - 1
        max_area = 0

        while l != r:
            # Calcular area y actualizar el máximo
            actual_area = (r - l) * min(heights[l], heights[r])
            max_area = max(actual_area, max_area)

            # Mover el puntero de menor altura
            # Decidimos por defecto que si coinciden solo cambiamos uno
            if heights[l] < heights[r]:
                l += 1

            elif heights[l] > heights[r]:
                r -= 1

            else:
                l += 1
        
        return max_area