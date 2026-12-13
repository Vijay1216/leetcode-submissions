#
# @lc app=leetcode id=13 lang=python3
#
# [13] Roman to Integer
#

# @lc code=start

class Solution:
    def romanToInt(self, s: str) -> int:
        values = {"I" : 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500,"CD" :400, 'M': 1000, "IX" : 9, "XL":40,  "CM" : 900, "XC" : 90 , "IV" : 4 }
        
        total = 0
        i = 0
        while i < (len(s)):
            if i < len(s) - 1 and s[i] + s[i+1] in values:
                total = total + values[s[i] + s[i+1]]
                i = i + 2
            else:
                total = total + values[s[i]]
                i = i + 1
        return total     
    
# @lc code=end

