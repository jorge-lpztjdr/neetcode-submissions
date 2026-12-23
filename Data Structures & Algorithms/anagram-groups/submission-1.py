class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        # Descomponer un string en una tupla (las tuplas son hasheables)
        def string_to_tuple(string: str):
            freq = [0] * 26
            initial = ord("a")
            for char in string:
                index = ord(char) - initial
                freq[index] += 1
            return tuple(freq) 

        groups = {}

        for string in strs:
            string_tuple = string_to_tuple(string)
            groups.setdefault(string_tuple, []).append(string)
            

        return list(groups.values())