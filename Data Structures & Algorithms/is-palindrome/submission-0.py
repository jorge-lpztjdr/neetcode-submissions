class Solution:
    def isPalindrome(self, s: str) -> bool:
        
        def normalise_string(s: str) -> str:

            res = []
            for c in s:
                if c.isalnum():
                    res.append(c.lower())

            # res = [c.lower() for c in s if c.isalnum()]

            return "".join(res)

        normalised_string = normalise_string(s)

        l, r = 0, len(normalised_string) - 1

        while l < r:
            if normalised_string[l] != normalised_string[r]:
                return False
            l += 1
            r -= 1 
            
        return True