'''  First Occurrence in Sorted
Solved
Difficulty: EasyAccuracy: 44.32%Submissions: 757K+Points: 2Average Time: 20m
Given a sorted array arr[] and an integer k, find the position(0-based indexing) at which k is present in the array using binary search. If k doesn't exist in arr[] return -1. 

Note: If multiple occurrences are there, please return the smallest index. '''


class Solution:
    def firstSearch(self, arr, k):
        # Code Here:
        
        for i in range (len(arr)) :
            if arr[i]== k:
                return i
        return -1
