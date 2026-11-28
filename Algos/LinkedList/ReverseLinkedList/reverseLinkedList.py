# Given the beginning of a singly linked list head, reverse the list, 
# and return the new beginning of the list.





# definition for singly linked list
class ListNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next = next


class Solution:
    def readList(self, head: ListNode | None) -> list[int]:
        result = []
        while head != None:
            result.append(head.value)
            head = head.next
        return result

    def reverseList(self, head: ListNode | None) -> list[int]:
        prev, curr = None, head
        result = []

        while curr:
            next = curr.next
            curr.next = prev
            prev = curr
            curr = next
        return prev
        


sol = Solution()
head = ListNode(0)
head.next = ListNode(1)
head.next.next = ListNode(2)
head.next.next.next = ListNode(3)
head.next.next.next.next = None
print(sol.readList(head))
# **************************
print(sol.reverseList(head))

# output: [3,2,1,0]




head = []
# print(sol.reverseList(head))
# output: []