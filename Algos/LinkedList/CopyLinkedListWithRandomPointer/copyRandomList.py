from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random

class Solution:

    def create(self, nums: list[list[int]]):
        # create linked list from nums
        dummy = ListNode(0)
        curr = dummy
        nodeDict = {}

        print("nums =", nums)
        for idx, num in enumerate(nums):
            newNode = ListNode(num[0],None,num[1])
            nodeDict[idx] = newNode
            curr.next = newNode
            curr = curr.next

        # populate random field
        head = dummy.next
        curr = head
        while curr:
            curr.random = nodeDict.get(curr.random)
            curr = curr.next

        head = dummy.next
        self.printLinkedList(head)
        return head

    def copyRandomList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        oldToCopy = { None: None }
        
        curr = head 
        while curr:
            newNode = ListNode(curr.val)
            oldToCopy[curr] = newNode
            curr = curr.next
        
        curr = head
        while curr:
            newNode = oldToCopy[curr]
            newNode.next = oldToCopy[curr.next]
            newNode.random = oldToCopy[curr.random]
            curr = curr.next

        return oldToCopy[head]

        


    def printLinkedList(self, head: Optional[ListNode]) -> None:
        curr = head
        result = []
        while curr:
            randomVal = curr.random.val if curr.random else None
            result.append([curr.val, randomVal])
            curr = curr.next
        print("final Result = ", result)

sol = Solution()
nums = [[3,None],[7,3],[4,0],[5,1]]
head = sol.create(nums)
head = sol.copyRandomList(head)
# Output: [[3,null],[7,3],[4,0],[5,1]]

nums = [[1,None],[2,2],[3,2]]
head = sol.create(nums)
head = sol.copyRandomList(head)
# Output: [[1,null],[2,2],[3,2]]




