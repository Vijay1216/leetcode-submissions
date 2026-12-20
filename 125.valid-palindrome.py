#
# @lc app=leetcode id=125 lang=python3
#
# [125] Valid Palindrome
#


# @lc code=start
class Solution:
    def isPalindrome(self, s: str) -> bool:
        s = s.lower()
        new_s = ""
        for c in s:
            if c.isalnum():
                new_s += c
        reverse_str = new_s[::-1]
        #  print("reverse_str", reverse_str, "original str", s)
        return reverse_str == new_s


# @lc code=end
