class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
    
        # Construir diccionario de frecuencias
        freq = {}
        for num in nums:
            freq[num] = freq.get(num, 0) + 1
        
        # Ordenar según la frecuencia
        ordered = sorted(freq, key=lambda num: freq[num], reverse=True)
        
        # Devolver los primeros k
        return ordered[:k]