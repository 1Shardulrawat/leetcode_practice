''' Count Digits in Number
Solved
Difficulty: EasyAccuracy: 42.13%Submissions: 142K+Points: 2
Given a number n, return the count of digits in this number.

Examples :

Input: n = 1567
Output: 4
Explanation: There are 4 digits in 1567, which are 1, 5, 6 and 7.
Input: n = 99999
Output: 5
Explanation: The number of digits in 99999 is 5. '''

class Solution:
    def countDigits(self, n: int) -> int:
        # Code here
        count =0
        num = n 
        if(num ==0):
            return 1
        
        else:
            while(num >0):
                ld=abs(num)%10
                count= count+1
                num=num//10
        return count
