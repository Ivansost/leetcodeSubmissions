class Solution:
    def maxArea(self, height: list[int]) -> int:
        l = 0
        r = len(height) - 1 

        maxarea = 0
        length = 0

        while l < r:

            length = r - l

            area = min(height[r],height[l]) * length

            if area > maxarea:
                maxarea = area

            if height[l] < height[r]:
                l+=1
            else:
                r-=1
        
        return maxarea