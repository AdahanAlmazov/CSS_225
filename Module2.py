#print(1 + 3)
#print("Module2.py")
#print("Module2.py executed")
#def printname(name="John Doe", age=None):
#    print("My name is", name )
#    if age != None:
#        print("My age is", age)
#    else:
#        return "Age not provided"
#
#printname(name="Alice", age=30)
#print()
#def calculate_age(year):
#    age = 2025 - year
#    return age
#
#mybornyear = int(input("Enter your birth year: ")) #Ask user for year of born and recast to integer
#calculate_age(mybornyear)
#myage = calculate_age(mybornyear)
#print("Your calculated age is:", myage)

#easy way to do it in one line
#print("Your calculated age is: ", (calculate_age(mybornyear)))  #recast to integer again, just to show that it can be done

print(4**3)

def power(base, exp):
    result = 1
    for i in range(exp):
        result = result * base
    return result   
print(power(4, 3))

"""
WHEN A FUNCTIOON IS PART OF A LIBRARY, IT IS CALLED A METHOD
"""

import math
PI =math.pi
print(PI)

#Need to share on a repository