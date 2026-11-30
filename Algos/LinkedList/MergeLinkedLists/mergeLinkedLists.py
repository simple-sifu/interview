class LinkNode:
    def __init__(self, value=0, next=None):
        self.value = value
        self.next= next


class Solution:

    def create(self, nums: list[int]) -> LinkNode:
        
        head = LinkNode(nums[0])
        curr = head

        for index in range(1, len(nums)):
            new = LinkNode(nums[index])
            curr.next = new
            curr = curr.next

        curr = head
        result = []
        while curr:
            result.append(curr.value)
            curr = curr.next
        print("LinkedList values =", result)

        return head

    def merge(self, l1: LinkNode | None, l2: LinkNode | None) -> LinkNode:

        head = LinkNode() # dummy node
        curr = head

        while l1 and l2:
            if l1.value < l2.value:
                curr.next = l1
                l1 = l1.next
            else:
                curr.next = l2
                l2 = l2.next
            curr = curr.next

        if l1:
            curr.next = l1

        if l2:
            curr.next = l2

        curr = head.next
        result = []
        while curr:
            result.append(curr.value)
            curr = curr.next
        print("result =", result)

        return head.next






sol = Solution()
nums = [0, 4, 5, 6, 8, 9, 10, 13]
l1 = sol.create(nums)

nums = [6, 8, 11, 22, 33]
l2 = sol.create(nums)

sol.merge(l1, l2)