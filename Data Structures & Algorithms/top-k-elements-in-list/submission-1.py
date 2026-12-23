class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        # Diccionario de frecuencias
        count = {}
        
        # Lista para extraerlas
        freqs = [[] for _ in range(len(nums) + 1)]

        # Almacenar frecuencias
        for num in nums:
            count[num] = count.get(num, 0) + 1

        # Pasarlas a la lista
        for num, frec in count.items():
            freqs[frec].append(num)

        # Extraer las k mejores
        res = []
        for i in range(len(freqs) - 1, 0, -1):
            for n in freqs[i]:
                res.append(n)

                if len(res) == k:
                    return res
