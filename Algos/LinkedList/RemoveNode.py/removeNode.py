# Given the head of a linked list and an integer n, remove the nth node
# from the end of the list and return its head.

from typing import Optional

class ListNode:

    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:

    def createList(self, nums: list[int]) -> Optional[ListNode]:
        head = ListNode();
        curr = head
        for num in nums:
            newNode = ListNode(num)
            curr.next = newNode
            curr = curr.next
        curr.next = None
        return head.next


    def removeNode(self, head: Optional[ListNode], index: int) -> ListNode:
        head = self.createList(nums)
        curr = head
        result = []
        while curr:
            result.append(curr.val)
            curr = curr.next
        print("linkedList values =", result)

        # offset right pointer 
        right = head
        while index > 0 and right:
            right = right.next
            index -= 1

        # left pointer will point one node before
        # node to be deleted
        # dummy will offset leftptr by one.
        dummy = ListNode(0, head)
        left = dummy
        while right:
            left = left.next
            right = right.next

        # delete nth node 
        left.next = left.next.next


        curr = dummy.next
        result = []
        while curr:
            result.append(curr.val)
            curr = curr.next
        print("final linked list result=", result)
        return dummy.next




sol = Solution()
# Input: 
nums = [1,2,3,4]
n = 2
# head = sol.removeNode(nums,n)
# Output: [1,2,4]


# Input: 
nums = [5]
n = 1
head = sol.removeNode(nums,n)
# Output: []