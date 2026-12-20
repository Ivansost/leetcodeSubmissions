class Solution:
    def eraseOverlapIntervals(self, intervals: list[list[int]]) -> int:

        intervals.sort()

        count = 0

        i = 0
        i2 = 1

        while i2 < len(intervals):

            if intervals[i2][0] < intervals[i][1]:
                count += 1

                if intervals[i2][1] < intervals[i][1]:
                    i = i2
                i2 += 1

            else:
                i = i2  
                i2 += 1

        return count