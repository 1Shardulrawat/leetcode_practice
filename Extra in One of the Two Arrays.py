''' Given two sorted arrays a[] and b[] of distinct elements. The first array has one element extra added in between. Return the index of the extra element.

Note: 0-based indexing is followed.

Examples:

Input: a[] = [2,4,6,8,9,10,12], b[] = [2,4,6,8,10,12]
Output: 4
Explanation: In the first array, 9 is extra added and it's index is 4.'''

class Solution:
    def findExtra(self, a: list[int], b: list[int]) -> int:
        # code here
        res=0
        hashmap={}
        for i in range(len(a)):
            hashmap[a[i]]= hashmap.get(a[i],0)+1
        
        for i in range(len(b)):
            hashmap[b[i]]= hashmap.get(b[i],0)+1
        
        for num  in hashmap:
            if  hashmap[num]==1:
                res=num
        
        return a.index(res)
        
