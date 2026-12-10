''' Repeating Character
Solved
Difficulty: EasyAccuracy: 61.13%Submissions: 33K+Points: 2Average Time: 30m
Given a string s, return the index of the first character that appears more than once in the string. If there is no repeated character, return -1.

Examples:

Input: s = "geeksforgeeks"
Output: 0
Explanation: We see that both 'e' and 'g' repeat as we move from left to right.But the leftmost is 'g' so we return leftmost index of 'g' that is 0.
Input: s = "abcd"
Output: -1
Explanation: No character repeats so we return -1. '''


class Solution:
    def repeatedCharacter(self, s):
        Hash_map = {}
        for i in range(len(s)):
            Hash_map[s[i]] = Hash_map.get(s[i], 0) + 1

        for i in range(len(s)):
            if Hash_map[s[i]] > 1:
                return i

        return -1
