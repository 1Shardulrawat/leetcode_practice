'''
Last Index of One
Solved
Difficulty: BasicAccuracy: 49.01%Submissions: 126K+Points: 1Average Time: 20m
Given a string s consisting only of '0' and '1', find the last index at which '1' occurs. If '1' is not present in the string, return -1.

Examples:

Input: s = "01001"
Output: 4
Explanation: Last index of  1 in given string is 4.
Input: s = "0"
Output: -1
Explanation: Since, 1 is not present, so output is -1.

'''
class Solution:
    def lastIndex(self, s: str) -> int:
        # code here
        for i in range (len(s)-1,-1,-1):
            if(s[i]=="1"):
                return i
        
        return -1
        
