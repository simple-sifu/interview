# Find Minimum in Rotated Sorted Array

# You are given an array of length n which was originally sorted in ascending order. 
# It has now been rotated between 1 and n times. For example, the array nums = [1,2,3,4,5,6] 
# might become:

# [3,4,5,6,1,2] if it was rotated 4 times.
# [1,2,3,4,5,6] if it was rotated 6 times.
# Notice that rotating the array 4 times moves the last four elements 
# of the array to the beginning. Rotating the array 6 times produces the original array.

# Assuming all elements in the rotated sorted array nums are unique, 
# return the minimum element of this array.

# A solution that runs in O(n) time is trivial, can you write an algorithm 
# that runs in O(log n) time?

class Solution:
    def findTarget(self, nums: list[int], target: int) -> int:
        l, r = 0, len(nums) - 1
        while l<=r:
            midpoint = (l+r)//2
            print("loop: l=", l, ", midpoint =", midpoint , ", r=", r)
            if target == nums[midpoint]:
                return midpoint

            # left side
            if nums[midpoint] >= nums[l]:
                if target > nums[midpoint] or target < nums[l]:
                    l = midpoint + 1
                else:
                    r = midpoint - 1

            # right side
            else:
                if target < nums[midpoint] or target > nums[r]:
                    r = midpoint - 1
                else:
                    l = midpoint + 1
        return -1
                




sol = Solution()
nums = [4, 5, 6, 7, 0, 1, 2]
target = 0
print("sol.findMin(nums) =", sol.findTarget(nums, target))
# output 4


nums = [3,4,5,6,1,2]
target = 1
print("sol.findMin(nums) =", sol.findTarget(nums))
# output 4


nums = [4,5,0,1,2,3]
print("sol.findMin(nums) =", sol.findTarget(nums))
# output 0


nums = [4,5,6,7]
print("sol.findMin(nums) =", sol.findTarget(nums))
# output 4


