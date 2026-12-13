#
# @lc app=leetcode id=21 lang=python3
#
# [21] Merge Two Sorted Lists
#

# @lc code=start
# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeTwoLists(self, list1: ListNode | None, list2: ListNode | None) -> ListNode | None:
        final_list = []
        lists = [list1, list2]
        for i in (lists):
            while i:
                final_list.append(i.val)
                i=i.next
        final_list.sort()
        return final_list
        #print("final_list = ", final_list)
# @lc code=end

