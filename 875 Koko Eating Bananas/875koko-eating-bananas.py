class Solution:
    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        
        #time it takes

        l = 1
        r = max(piles)

        while l < r:
            
            mid = (l + r) // 2

            count = 0
            for i in piles:

                count += math.ceil(i / mid)

            if count <= h:
                r = mid 

            else: 
                l = mid + 1

        return l

            