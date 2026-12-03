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
            curr.val = num
            curr = curr.next

        curr = head
        result = []
        while curr:
            result.append(curr.val)
            curr = curr.next

        print("result =", result)    

        return head

    def reorderList(self, head: ListNode) -> None:
        # find middle
        slowNode = fastNode = head
        while fastNode and fastNode.next:
            slowNode = slowNode.next
            fastNode = fastNode.next.next

        # reverse second half
        currNode = slowNode.next
        prevNode = slowNode.next = None
        while currNode:
            nextNode = currNode.next
            currNode.next = prevNode
            prevNode = currNode
            currNode = nextNode

        # merge two halfs
        head1, head2 = head, prevNode

        while head2:
            nextNode1, nextNode2 = head1.next, head2.next
            head1.next = head2
            head2.next = nextNode1
            head1, head2 = nextNode1, nextNode2



sol = Solution()

nums = [4,5,2,3,2,4,3]
sol.createLinkedList(nums)