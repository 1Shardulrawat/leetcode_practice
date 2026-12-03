Second Largest
Solved
Difficulty: EasyAccuracy: 26.72%Submissions: 1.7MPoints: 2Average Time: 15m
Given an array of positive integers arr[], return the second largest element from the array. If the second largest element doesn't exist then return -1.

Note: The second largest element should not be equal to the largest element.

Examples:

Input: arr[] = [12, 35, 1, 10, 34, 1]
Output: 34
Explanation: The largest element of the array is 35 and the second largest element is 34.
class Solution:
    def getSecondLargest(self, arr):
        # code here
        j = k = float('-inf')
        for i in range (len(arr)):
            if(arr[i]>j):
                j=arr[i]
        for i in  range (len(arr)):
            if (arr[i]> k and j >arr[i]):
                k=arr[i]
        if (k==float('-inf')):
            return -1
        return k
