class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        
        freq = {}
        freqL = []

        ans = []
        
        for num in nums:
            freq[num] = freq.get(num,0) + 1

        for j, i in freq.items():
            freqL.append([i,j])

        freqL.sort(reverse=True)
        
        for res in range(k):
            ans.append(freqL[res][1])

        return ans