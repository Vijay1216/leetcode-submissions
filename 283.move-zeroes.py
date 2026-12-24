#
# @lc app=leetcode id=283 lang=python3
#
# [283] Move Zeroes
#


# @lc code=start
class Solution:
    def moveZeroes(self, nums: list[int]) -> None:
        new_num = []
        zero_count = 0
        # for non zero in the array
        for i in range(len(nums)):
            if nums[i] != 0:
                new_num.append(nums[i])
            else:
                zero_count += 1
        nums[:] = new_num + [0] * zero_count


# Do not return anything, modify nums in-place instead.


# @lc code=end
