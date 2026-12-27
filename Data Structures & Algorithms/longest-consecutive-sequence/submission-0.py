class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        
        number_set = set(nums)
        max_length = 0

        for n in number_set:
            
            # Inicio de secuencia
            if n-1 not in number_set:
                actual_length = 1
                sucessor = n + 1
                while sucessor in number_set:
                    actual_length += 1
                    sucessor += 1
                max_length = max(max_length, actual_length)
        
        return max_length