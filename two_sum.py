# Given an array of integers `nums` and an integer `target`,
# return the indices of the two numbers such that they add up
# to the target.
#
# Assumptions:
# 1. Exactly one valid solution exists.
# 2. You may not use the same element twice.
# 3. The answer can be returned in any order.
#
# Example:
# nums = [2, 7, 11, 15]
# target = 9
#
# Output:
# [0, 1]

#BRUTE FORCE SOLUTION 
# In this method the Time complexity is O(n^2) and space complexity is O(1)

def two_sum(nums, target):
    for i in range(len(nums)) :
        for j in range(i + 1, len(nums)) :
            if nums[i] + nums[j] == target :
                return [i,j]
        return []

num = [2, 7, 11, 15]
target = 9

print(two_sum(num, target))



# Hash Map method or Dictinory Method
# in this MEthod Time complexity is O(n) and space complexity is O(n)

class Solution:
    def twoSum(self, nums, target):
        hashmap = {} 
        for i in range(len(nums)) :
            hashmap[nums[i]] = i
        for i in range(len(nums)):
            remaninig = target - nums[i]
            if remaninig in hashmap and hashmap[remaninig] != i:
                return [i , hashmap[remaninig]]
        
        return []