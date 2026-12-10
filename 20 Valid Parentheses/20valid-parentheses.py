class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        
        stack = []

        if len(s) <= 1:
            return False

        for i in range(len(s)):
 
            if s[i] == "(" or s[i] == "{" or s[i] == "[":
                stack.append(s[i])
            else:
                if stack:

                    if s[i] == ")" and stack[-1] == "(":
                        stack.pop()
                    elif s[i] == "]" and stack[-1] == "[":
                        stack.pop()
                    elif s[i] == "}" and stack[-1] == "{":
                        stack.pop()
                    else:
                        return False
                else:
                    return False
            
        if stack:
            return False
        return True
