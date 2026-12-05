''' Given a positive integer n, reverse its digits and return the resulting number. Any leading zeroes in the reversed number should be removed.
Examples:

Input: n = 122
Output: 221
Explanation: By reversing the digits of number, number will change into 221.
Input : n = 200
Output: 2
Explanation: By reversing the digits of number, number will change into 2.
Input : n = 12345 
Output: 54321
Explanation: By reversing the digits of number, number will change into 54321.'''
class Solution:
	def reverseDigits(self, n: int) -> int:
	    num = n 
	    rev =0
	    while(num>0):
	        last_digit=num%10
	        rev = rev *10 +last_digit
	        num=num//10
	    return rev
