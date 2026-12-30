'''Rotation Count
Solved
Difficulty: EasyAccuracy: 23.16%Submissions: 386K+Points: 2Average Time: 20m
Given an increasing sorted array arr[] containing distinct integers, the array has been rotated k times to the right. Find the value of k.

Examples:

Input: arr[] = [5, 1, 2, 3, 4]
Output: 1
Explanation: The given array is [5, 1, 2, 3, 4]. The original sorted array is [1, 2, 3, 4, 5]. We can see that the array was rotated 1 time to the right.
Input: arr[] = [1, 2, 3, 4, 5]
Output: 0
Explanation: The given array is not rotated.
Input: arr[] = [6, 9, 2, 4]
Output: 2
Explanation: The original array is [2, 4, 6, 9] and we get the above array after two rotations. '''
class Solution:
    def findKRotation(self, arr: list[int]) -> int:
        min_val= min(arr)
        return arr.index(min_val)
