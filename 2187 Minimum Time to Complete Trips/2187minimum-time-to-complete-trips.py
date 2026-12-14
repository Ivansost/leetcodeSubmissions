class Solution:
    def minimumTime(self, time: list[int], totalTrips: int) -> int:
        
        left = 1

        right = max(time) * totalTrips

        while left < right:
            mid = (left + right) // 2

            total = 0 
            
            for i in time:
                total += mid // i

            if total < totalTrips:
                left = mid + 1

            else:
                right = mid

        return left