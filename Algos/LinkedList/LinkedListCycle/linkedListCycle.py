# Given the beginning of a linked list head, return true if there is a cycle in the 
# linked list. Otherwise, return false.

# There is a cycle in a linked list if at least one node in the list can be visited 
# again by following the next pointer.

# Internally, index determines the index of the beginning of the cycle, if it exists. 
# The tail node of the list will set it's next pointer to the index-th node. If 
# index = -1, then the tail node points to null and no cycle exists.

class LinkNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:

    def createList(self, nums: list[int], index: int):
        head = LinkNode()
        saveNode = {}
        curr = head
        for id, num in enumerate(nums):
            new = LinkNode(num)
            curr.next = new
            curr = curr.next
            saveNode[id] = new
        if index == -1:
            curr.next = None
        else:
            curr.next = saveNode.get(id)


        # logging results
        # ----------------
        # curr = head.next
        # result = []
        # while curr:
        #     result.append(curr.val)
        #     curr = curr.next
        # print("conclusion: result=", result)

        return head.next

    def hasCycle(self, head: LinkNode) -> bool:
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if fast is slow:
                return True
        return False




# Input: 
head = [1,2,3,4]
index = 1
sol = Solution()
head = sol.createList(head, index)
print("sol.hasCycle(head)=", sol.hasCycle(head))
# Output: true