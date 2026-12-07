'''
Given a number N, find the sum of all its factors.


Example 1:

Input: N = 30
Output: 72
Explanation: Factors sum 1 + 2 + 3 + 5 
+ 6 + 10 + 15 + 30 = 72 '''
class Solution:
    def factorSum(self, N):
        total = 0
        i = 1
        while i * i <= N:
            if N % i == 0:
                total += i
                if i != N // i:  # Taaki perfect square ka root (jaise 36 mein 6) do baar add na ho
                    total += N // i
            i += 1
        return total
