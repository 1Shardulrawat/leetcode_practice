'''Search in a Row-Column Sorted
Solved
Difficulty: EasyAccuracy: 41.62%Submissions: 215K+Points: 2Average Time: 15m
Given a 2D integer matrix mat[][], where every row and column is sorted in increasing order and a number x, return true if the element x is present in the matrix. Otherwise, return false.'''
class Solution:
	def matSearch(self, mat, x):
		# code here()
		for i in range(len(mat)):
		    for j in range (len(mat[0])):
		        if(mat[i][j]==x):
		            return True
		return False
