''' Remove Consonants
Solved
Difficulty: BasicAccuracy: 22.63%Submissions: 39K+Points: 1
Given a string s, remove all consonants and return the modified string containing only vowels.

If the string does not contain any vowels, return an empty string.

Examples:

Input: s = "abEkipo"
Output: "aEio"
Explanation: a, E, i, o are only vowels in the string.
Input: s = "rrty"
Output: ""
Explanation: There are no vowels. '''

class Solution:
    def remConsonants(self, s):
        # code here
        str = ""
     
        for i in range (len(s)):
            if(s[i]=="a" or s[i]=="e" or s[i]=="i" or s[i]=="o"  or s[i]=="u" or s[i]=="A" or s[i]=="E" or s[i]=="I" or s[i]=="O"  or s[i]=="U"):
                str+=s[i]
        return str
