#Adahan Zaiyrbekov
#October 7, 2025
#Basic Lab Tasks



print("Hello, World!!!")





user_name = input("What is your name?: ")
if user_name == "Adahan":
    print("Greetings dude!: ", user_name)
elif user_name == "Antonio":
    print("Greetings Professor!", user_name)
else:
    print("Unknown user, please try one more time!")



from math import pi
user_radius = float(input("Please enter the radius for your circle: "))
area = pi * user_radius ** 2

print("Your circle area is: ", area)

def compute_mpg():
    user_miles = float(input("Please write your driven miles: "))     #easy way just write this part, but we can convert it into the function and use it everywhere in our code.
    user_gallons = float(input("Please write your used gallons: "))   #easy way just write this part, but we can convert it into the function and use it everywhere in our code.
    user_mpg = user_miles / user_gallons                              #easy way just write this part, but we can convert it into the function and use it everywhere in our code.
    print(f"\nYour MPG is {user_mpg:.2f}")                            #easy way just write this part, but we can convert it into the function and use it everywhere in our code.
compute_mpg()


def compute_cel():
    celcius = float(input("Please write degree in celcius: "))
    fehrenheit = celcius * 1.8 + 32
    print(f"\n The Celcius degrees: {celcius:.1f} is in Fehrenheit degrees will be  {fehrenheit:.1f}")
compute_cel()


start_day = int(input("Enter the starting day number (0 for Sunday, 6 for Saturday): "))
stay_length = int(input("Enter the length of your stay (in nights): "))

return_day = (start_day + stay_length) % 7
print("You will return on day number:", return_day)
