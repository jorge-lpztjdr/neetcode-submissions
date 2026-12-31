class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        
        combine = list(zip(position, speed))
        #Ordenamos por posición
        ordered = sorted(combine, key = lambda x: x[0], reverse=True) 
        s = []

        for p, v in ordered:
            
            arrival_time = (target - p) / v
            
            if not s or s[-1] < arrival_time:
                s.append(arrival_time)

        
        return len(s)
