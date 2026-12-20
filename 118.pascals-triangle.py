#
# @lc app=leetcode id=118 lang=python3
#
# [118] Pascal's Triangle
#


# @lc code=start
class Solution:
    def generate(self, numRows: int) -> list[list[int]]:
        k = [[1]]

        for i in range(1, numRows):
            k.append([0] * (i + 1))
            for j in range(i + 1):
                # Print 1 for first and last element on every row
                if j == 0 or j == i:
                    k[i][j] = 1
                else:

                    k[i][j] = k[i - 1][j - 1] + k[i - 1][j]
        return k


# @lc code=end
