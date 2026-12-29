'''Power Using Recursion
Solved
Difficulty: BasicAccuracy: 75.78%Submissions: 69K+Points: 1
Given two integers n and p, calculate and return n raised to the power p (i.e., np).

Examples:

Input: n = 9, p = 9 
Output: 387420489
Explanation: 9 raised to power 9 is 387420489.
Input: n = 2, p = 9
Output: 512
Explanation: 2 raised to power 9 is 512.'''
class Solution:
    def recursivePower(self, n: int, p: int) -> int:
        # code here
        if(p==0):
            return 1
        return n*self.recursivePower(n,p-1)
        
