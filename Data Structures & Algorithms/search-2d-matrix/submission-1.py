class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        
        l = 0
        r = len(matrix) - 1

        # Primero seleccionamos la fila en la que buscar

        while l < r:
            mid = l + (r - l)//2

            if target > matrix[mid][-1]:
                l = mid + 1
            else:
                r = mid

            
        # En este punto, l y r coinciden
        row = l

        # Una vez tenemos la fila candidata buscamos dentro de ellas con binary search normal
        l = 0
        r = len(matrix[0]) - 1

        while l <= r:
            mid = l + (r - l)//2

            if matrix[row][mid] == target:
                return True
            elif matrix[row][mid] > target:
                r = mid - 1
            else: 
                l = mid + 1
            
        return False