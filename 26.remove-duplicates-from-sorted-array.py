#
# @lc app=leetcode id=26 lang=python3
#
# [26] Remove Duplicates from Sorted Array
#

# @lc code=start
class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        unique_num = sorted(set(nums))
        nums[:len(unique_num)] = unique_num
        return len(unique_num)

# @lc code=end

