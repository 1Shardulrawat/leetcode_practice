# Lets import our pandas library as pd  

import pandas as pd

# now fisrt off all create a list  a list then convert into the series
marks= [78,85, 90,66,72]
s= pd.Series(marks)  # our list is being converted into pandas series

# Now lets print all the reuqired Fileds
print("Series values:", s.values)
print("Index:", s.index)
print("Data type:", s.dtype)

## Now lets access

print("The first element of the series is :" , s[0]) # using the basic indexing 

print ("Last two Element of the Series : " , s.tail(2)) # using  the tail function will provide us with idea of element from the bottom of series
