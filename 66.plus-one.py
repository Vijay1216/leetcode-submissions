#
# @lc app=leetcode id=66 lang=python3
#
# [66] Plus One
#

# @lc code=start
class Solution:
    def plusOne(self, digits: list[int]) -> list[int]:
        num = int("".join(map(str, digits)))
        final_num = num +1
        digits = [int(i) for i in str(final_num)]
        return digits
# @lc code=end

