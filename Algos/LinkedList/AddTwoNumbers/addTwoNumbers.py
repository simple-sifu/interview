# You are given two non-empty linked lists, l1 and l2, where each represents a 
# non-negative integer.

# The digits are stored in reverse order, e.g. the number 321 is represented 
# as 1 -> 2 -> 3 -> in the linked list.

# Each of the nodes contains a single digit. You may assume the two numbers do 
# not contain any leading zero, except the number 0 itself.

# Return the sum of the two numbers as a linked list.

from typing import Optional

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def createLinkedList(self, nums: list[int]) -> Optional[ListNode]:
        # create dummy node
        dummy = ListNode(0)
        curr = dummy

        # loop thru all numbers and create nodes
        for num in nums:
            newNode = ListNode(num)
            curr.next = newNode
            curr = curr.next

        self.printList(dummy.next)
        return dummy.next

    def printList(self, head: Optional(ListNode)):
        
        curr = head
        result = []
        while curr:
            result.append(curr.val)
            curr = curr.next
        print("result =", result)



    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode()
        curr = dummy
        carry = 0

        while l1 or l2 or carry:

            # get values from both nodes
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0


            # sum up values for both and carry 
            values = val1 + val2 + carry
            carry = values // 10
            sum = values % 10
            print("values =", values, ", carry=", carry, ", sum=", sum)

            # add sum to new node
            curr.next = ListNode(sum)

            # update ptrs
            curr = curr.next
            l1 = l1.next if l1 else None
            l2 = l2.next if l2 else None

        
        self.printList(dummy.next)
        return dummy.next



sol = Solution()
l1 = [1,2,3]
l2 = [4,5,6]
link1 = sol.createLinkedList(l1)
link2 = sol.createLinkedList(l2)
sol.addTwoNumbers(link1, link2)
# Output: [5,7,9]

l1 = [9] 
l2 = [9]
link1 = sol.createLinkedList(l1)
link2 = sol.createLinkedList(l2)
sol.addTwoNumbers(link1, link2)
# Output: [8,1]