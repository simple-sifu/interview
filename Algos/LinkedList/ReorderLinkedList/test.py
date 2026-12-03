# You are given the head of a singly linked-list.

# The positions of a linked list of length = 7 for example, can intially be represented as:
# [0, 1, 2, 3, 4, 5, 6]

# Reorder the nodes of the linked list to be in the following order:
# [0, 6, 1, 5, 2, 4, 3]

# In the general case, label the nodes by their original zero-based positions from 0 to n - 1. 
# After reordering, those original positions appear in this order:

# [0, n-1, 1, n-2, 2, n-3, ...]
# These numbers represent node positions, not the values stored in the nodes.

# You may not modify the values in the list's nodes, but instead you must reorder 
# the nodes themselves.


class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:

    def createLinkedList(self, nums: list[int]) -> ListNode:

        head = ListNode()
        curr = head

        for num in nums:
            nextNode = ListNode(num)
            curr.next = nextNode
            curr = curr.next

        # curr = head.next
        # result = []
        # while curr:
        #     result.append(curr.val)
        #     curr = curr.next
        # print("result =", result)    

        return head.next

    def reorderList(self, head: ListNode) -> ListNode:
        # find middle
        fastNode = slowNode = head
        while fastNode and fastNode.next:
            slowNode = slowNode.next
            fastNode = fastNode.next.next

        # reorder second half
        currNode = slowNode.next
        prevNode = slowNode.next = None
        while currNode:
            # nextNode
            nextNode = currNode.next
            # currNode
            currNode.next = prevNode
            # prevNode
            prevNode = currNode
            # currNode
            currNode = nextNode

        # merge both linked lists
        curr1, curr2 = head, prevNode
        while curr2:
            nextNode1, nextNode2 = curr1.next, curr2.next
            curr1.next = curr2
            curr2.next = nextNode1
            curr1, curr2 = nextNode1, nextNode2


        # curr = head
        # result = []
        # while curr:
        #     result.append(curr.val)
        #     curr = curr.next
        # print ("final result =", result)
        return head


sol = Solution()

nums = [0,1,2,3,4,5,6]
head = sol.createLinkedList(nums)
head = sol.reorderList(head)
curr = head
result = []
while curr:
    result.append(curr.val)
    curr = curr.next
print("result =", result)


nums = [2,4,6,8]
head = sol.createLinkedList(nums)
head = sol.reorderList(head)
curr = head
result = []
while curr:
    result.append(curr.val)
    curr = curr.next
print("result =", result)