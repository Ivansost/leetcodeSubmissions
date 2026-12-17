class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
        numsmap = set()

        i = 0
        
        while i < len(nums):
            if nums[i] not in numsmap:
                numsmap.add(nums[i])
                i+=1

            else:
                nums.remove(nums[i])


        k = len(nums)

        return k



