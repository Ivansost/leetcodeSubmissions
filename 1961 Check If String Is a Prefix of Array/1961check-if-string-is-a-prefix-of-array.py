class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        
        res_str = ""
        for i in range(len(words)):
            res_str += words[i]
            if res_str == s:
                return True

        return False