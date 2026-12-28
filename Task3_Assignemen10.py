# Task 3  Python Functionalities on Series

# For The Python Functionalities Task We Will be Using The Above series 'Marks'

Max_val = marks.max ()  # this will provide us with the minimum value from our marks series
print("Maxium Value :", Max_val)
print()

Min_val=marks.min() # this will provide us with the minimum value from our marks series
print("Minimum Value :", Min_val)
print()


Sum_val = marks.sum() # this will provide us with the Sum of marks  from our marks series
print("Sum of Vlues" , Sum_val)
print()

Mean_val = marks.mean()  # this will provide us with the mean value from our marks series
print("Mean Value :", Mean_val)

# This will provide us with the detail who is passed  and who is failed
Passed = marks.apply(lambda m : True if m>=70 else False ) # We use apply() function to apply lambda  function on over our series
print(Passed)

# Now lets get the count of the students who are passed
Passed_Student = Passed.sum()
print("Number Of Students are passed are :" , Passed_Student)
