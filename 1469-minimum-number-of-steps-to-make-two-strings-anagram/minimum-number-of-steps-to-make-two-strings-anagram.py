class Solution:
    def minSteps(self, s: str, t: str) -> int:
        
        freqS = {}
        freqT = {}

        for i in s:
            freqS[i] = freqS.get(i, 0) + 1

        for i in t:
            freqT[i] = freqT.get(i, 0) + 1

        steps = 0

        for ch, count_s in freqS.items():
            count_t = freqT.get(ch,0)

            if count_s > count_t:
                steps += count_s - count_t 

        return steps