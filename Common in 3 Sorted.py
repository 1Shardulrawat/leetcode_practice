''' Common in 3 Sorted
Difficulty: EasyAccuracy: 22.16%Submissions: 467K+Points: 2
Given three sorted arrays in non-decreasing order, return all common elements in non-decreasing order across these arrays.

If there are no common, return an empty array.
Include each common element only once in the output.
Examples :

Input: a[] = [1, 5, 10, 20, 40, 80], b[] = [6, 7, 20, 80, 100], c[] = [3, 4, 15, 20, 30, 70, 80, 120]
Output: [20, 80]
Explanation: The elements 20 and 80 appear in all three arrays a, b, and c, making them the only common elements, so the output is [20, 80]. '''

class Solution:
    def commonElements(self, a: list[int], b: list[int], c: list[int]) -> list[int]:
        # code here
        hashmap = {}
        list =[]
        seta= set(a)
        setb= set(b)
        setc= set(c)
        
        for i in seta:
            hashmap[i] = hashmap.get(i,0)+1
        
        for i in setb:
            hashmap[i] = hashmap.get(i,0)+1
        
        for i in setc:
            hashmap[i] = hashmap.get(i,0)+1
       
            
        for num in hashmap:
            if hashmap[num]==3:
                list.append(num)
        
        return sorted(list)
            
