class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        
        intervals.sort()

        merged = [intervals[0]]

        for start, end in intervals[1:]:
            last_end = merged[-1][1]

            #if start is less or equal, the end of the result array to the new one.
            if start <= last_end: 
                merged[-1][1] = max(last_end, end)

            else:
                merged.append([start, end])

        return merged