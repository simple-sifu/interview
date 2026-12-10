# You are given an array of integers nums containing n + 1 integers. Each integer 
# in nums is in the range [1, n] inclusive.

# There is exactly one repeated integer in nums, and every other integer appears at most once.
# Return the repeated integer.

# difficulty, you must solve this problem without modifying the array so you can't sort it.
# only use constant extra space which means only one memory.

class Solution:

    def findDuplicate(self, nums: list[int]):
        fast = slow = 0
        while True:
            slow = nums[slow]
            fast = nums[nums[fast]]
            if slow == fast:
                break
        
        slow2 = 0
        while True:
            slow = nums[slow]
            slow2 = nums[slow2]
            if slow == slow2:
                return slow2
            



# Input: 
nums = [1,2,3,2,2]
sol = Solution()
print("nums =", nums, ", repeated number = ", sol.findDuplicate(nums))
# Output: 2



# Input: 
nums = [1,2,3,4,4]
sol = Solution()
print("nums =", nums, ", repeated number = ", sol.findDuplicate(nums))
# Output: 4