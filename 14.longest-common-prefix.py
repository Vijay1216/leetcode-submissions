#
# @lc app=leetcode id=14 lang=python3
#
# [14] Longest Common Prefix
#

# @lc code=start
class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        commonprefix = ""
        for i in range(len(strs[0])):
            matchFound = 1
            for j in range(1, len(strs)):
                
                if strs[j] == "" or strs[0][0]!=strs[j][0]:
                    return ""
                if i< len(strs[j]) and strs[0][i] == strs[j][i]:
                    matchFound = matchFound + 1;
        #    print("matchFound=",matchFound, "i=",i, "commonprefix=", commonprefix) 
            if matchFound == len(strs):
                commonprefix = commonprefix + strs[0][i] 
            else:       
                return commonprefix   
        return commonprefix    

# @lc code=end

