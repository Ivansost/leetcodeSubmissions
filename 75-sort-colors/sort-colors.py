class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        
        colourMap = {}
        res = []

        idx = 0

        for i in nums:
            colourMap[i] = colourMap.get(i,0) + 1

        for i in range(colourMap.get(0, 0)):
            nums[idx] = 0
            idx += 1
        for i in range(colourMap.get(1, 0)):
            nums[idx] = 1
            idx += 1
        for i in range(colourMap.get(2, 0)):
            nums[idx] = 2
            idx += 1
