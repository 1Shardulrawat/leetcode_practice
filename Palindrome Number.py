''' 
You are given an integer n. Your task is to find if it is a palindrome.

Examples:

Input: n = 555
Output: true
Explanation: The number 555 reads the same backward as forward, so it is a palindrome.
Input: n = 123
Output: false
Explanation: The number 123 reads differently backward (321), so it is not a palindrome.
'''

class Solution:
    def isPalindrome(self, n):
		# code here
		num = abs(n)
		res=0
		ld=0
		while (num>0):
		    ld=abs(num)%10
		    res=res*10+ld
		    num = num // 10
	    return abs(n)==res
