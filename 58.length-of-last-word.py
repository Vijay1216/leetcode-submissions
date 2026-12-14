#
# @lc app=leetcode id=58 lang=python3
#
# [58] Length of Last Word
#

# @lc code=start
class Solution:
    def lengthOfLastWord(self, s: str) -> int:
      #  for i in range(len(s)):
        last_word = s.split()[-1]
        return len(last_word)
# @lc code=end

