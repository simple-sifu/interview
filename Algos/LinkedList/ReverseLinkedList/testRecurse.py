# Given the beginning of a singly linked list head, reverse the list, 
# and return the new beginning of the list.

# definition for singly linked list
from multiprocessing import current_process


class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next


class Solution:

    def create(self, nums: [int] ) -> ListNode:
        head = ListNode(nums[0])
        curr = head

        for index in range(1, len(nums) - 1):
            new = ListNode(nums[index])
            curr.next = new
            curr = new

        curr = head
        result = []
        while curr:
            result.append(curr.value)
            curr = curr.next
    
        print (result)
        return head

    def reverseList(self, head: ListNode | None) -> list[int]:
        prev, curr = None, head

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev


    def recurseList(self, head: ListNode | None) -> ListNode | None:

        if not head:
            return None

        newHead = head
        if head.next:
            newHead = self.recurseList(head.next)
            head.next.next = head
        head.next = None

        return newHead


    def readList(self, head: ListNode | None) -> list[int]:

        curr = head
        result = []
        while curr:
            result.append(curr.value)
            curr = curr.next
        return result

        


sol = Solution()
nums = [0, 1, 2, 3, 4]
head = sol.create(nums)

# **************************
head = sol.reverseList(head)
print(sol.readList(head))

# output: [3,2,1,0]




head = []
# print(sol.reverseList(head))
# output: []