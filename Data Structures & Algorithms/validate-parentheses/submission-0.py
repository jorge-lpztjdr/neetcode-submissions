class Solution:
    def isValid(self, s: str) -> bool:
        
        pairs = {
            ")" : "(",
            "]" : "[",
            "}" : "{"
        }

        st = []

        for c in s:
            if c not in pairs:
                st.append(c)
            else:
                if not st or pairs[c] != st.pop():
                    return False
        
        return not st