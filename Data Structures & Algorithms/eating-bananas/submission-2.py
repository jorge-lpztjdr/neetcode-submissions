class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
               
        l = 1
        r = max(piles)

        while l <= r:

            m = l + (r - l) // 2
            time = sum(math.ceil(pile / m) for pile in piles)

            if time <= h:
                r = m - 1
            else :
                l = m + 1

        return l 

