#
# @lc app=leetcode id=20 lang=python3
#
# [20] Valid Parentheses
#

# @lc code=start

class Solution:
    def isValid(self, s: str) -> bool:
        vp = []
        vpo = ["[", "{", "("]
        vpc = ["]", "}", ")"]

        for i in range(len(s)):
            ch = s[i]
            if ch in vpo:
                vp.append(ch)
            else:
                if len(vp) == 0:
                    return False
                lastOpenBracket = vp.pop()
                closingBracketIndex = vpc.index(ch)
                if lastOpenBracket != vpo[closingBracketIndex]:
                    return False
        if len(vp) == 0:
            return True
        return False        
                

# @lc code=end