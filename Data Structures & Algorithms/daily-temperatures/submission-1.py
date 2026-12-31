class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        
        s = []
        res = [0] * len(temperatures)

        for i, t in enumerate(temperatures):

            while s and s[-1][1] < t:
                s_idx, s_tmp = s.pop()
                res[s_idx] = i - s_idx 
            s.append((i, t))
        return res