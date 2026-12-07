''' Given a number n, check if the number is perfect or not. A number is said to be perfect if sum of all its factors excluding the number itself is equal to the number.

Examples:

Input: n = 6
Output: true 
Explanation: Factors of 6 are 1, 2, 3 and 6. Excluding 6 their sum is 6 which is equal to n itself. So, it's a Perfect Number.  '''
class Solution:
    def isPerfect(self, n):
        if n <= 1:
            return False

        total = 1  # 1 har number (>1) ka proper divisor hota hai
        i = 2
        while i * i <= n:
            if n % i == 0:
                total += i
                if i != n // i:  # Taaki square root (jaise 36 mein 6) do baar add na ho
                    total += n // i
            i += 1

        return total == n
