class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        
        sumLeft = []
        sumRight = []

        for i in range(len(nums)):

            sumLeft = nums[:i]
            sumRight = nums[i + 1:]

            if sum(sumLeft) == sum(sumRight):
                return i

        return -1

        

            