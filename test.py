import math, random, os

# Non-descriptive variable names 
x = 0
y = []

# Non-recommended case use 
# b is unused 
# c is a mutable default argument 
def DoStuff(a,b,c=[]):
    # Non-recommended us of global state 
    global x
    x = x + 1

    for i in range(0,len(a)):
        try:
            if a[i] % 2 == 0:
                y.append(a[i])
            else:
                pass
        # Except that doesn't do anything 
        except:
            pass
    
    # Printing within a function
    print("Done")
    return c

DoStuff([1,2,3,"hello",4], None)
DoStuff([5,6])
print(y)