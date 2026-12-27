class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        number_set = set(nums)
        max_length = 0

        for n in number_set:
            
            # Inicio de secuencia
            if n-1 not in number_set:
                current_length = 1
                successor = n + 1
                while successor in number_set:
                    current_length += 1
                    successor += 1
                max_length = max(max_length, current_length)
        
        return max_length