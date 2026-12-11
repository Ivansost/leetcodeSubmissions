class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:



        prefix = ""
        oldprefix = ""

        firstWord = strs[0]
        
        for i in range(len(firstWord)):

            prefix = firstWord[:i + 1]

            for j in range(len(strs)):

                if strs[j][:i + 1] != prefix:
                    return oldprefix
            
            oldprefix = prefix

        return oldprefix

