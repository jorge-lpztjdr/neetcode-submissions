class Solution:

    def encode(self, strs: List[str]) -> str:
        delimiter = "#"
        res = []
        for word in strs:
            # Añadir longitud
            res.append(str(len(word)))
            # Añadir delimitador
            res.append(delimiter)
            # Añadir palabra
            res.append(word)

        return "".join(res)

    def decode(self, s: str) -> List[str]:
        
        res = []
        i = 0
        n = len(s)

        while i < n:
            j = i
            while s[j] != "#":
                j += 1
            
            length = int(s[i:j])
            res.append(s[j + 1 : j + 1 + length])
            i = j + 1 + length
        
        return res