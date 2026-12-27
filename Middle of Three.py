class Solution:
    def middle(self, a, b, c):
        if(b<a<c) or (b>a>c):
            return a 
        elif (a<b<c) or (a>b>c):
            return b
        else:
            return c
        
      
