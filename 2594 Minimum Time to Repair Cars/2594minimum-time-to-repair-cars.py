class Solution:
    def repairCars(self, ranks: list[int], cars: int) -> int:
        
        left = 1

        #find the max min amount

        #eg ranks = [5,1,8] , cars = 6
        #right = 1*6*6 = 36 mins
        right = min(ranks) * cars * cars
        #counting cars
        total = 0

        #now we are checking binary search based off that to find the time
        while left < right:

            mid = (left + right) // 2 #18 mins

            total = 0 

            for i in ranks: 
                #do our time, divided by the rank, find the square root(or raise to power of 1/2)
                total += math.isqrt(mid // i)

            #if the total amount of cars we get is less then the ammount of cars we have
            #increase the left to allow the min to be more time.
            if total < cars:
                left = mid + 1
            #else too many cars so we set the right to be out mid point
            else:
                right = mid

        return left


