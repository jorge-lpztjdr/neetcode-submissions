class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        
        VACIO = "."
        tamaño = 9

        digitos = set()

        # Comprobar filas
        for i in range(tamaño):
            fila = board[i]
            for c in fila:
                if c != VACIO:
                    if c in digitos:
                        return False
                    digitos.add(c)
            digitos.clear()
        

        # Comprobar columnas
        for i in range(tamaño):
            for j in range(tamaño):
                c = board[j][i]
                if c != VACIO:
                    if c in digitos:
                        return False
                    digitos.add(c)
            digitos.clear()

        # Comprobar las subcuadrículas
        for i in range(0, 9, 3):
            for j in range(0, 9, 3):
                for k in range(i, i+3):
                    for t in range(j, j+3):
                        c = board[k][t]
                        if c != VACIO:
                            if c in digitos:
                                return False
                            digitos.add(c)
                digitos.clear()

        return True       