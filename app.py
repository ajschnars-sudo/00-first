print("Hello World") 

# Hashtags in Python are used to add comments 
# this will not be run or interpreted by python.

#our fisrt variable!
first_name = "John" #note: This is a string. It is surrounded with wuotes ""
print(first_name)
sport = "cross country"

#fstrings - allow you to embed variables inside strings.
# print (f"') - use {} to embed variables
print(f"{first_name} likes {sport}.")

#int (or integer) demo:
age = 100 #Note this integer is Not in quotes
#bill likes cross country and is 100 years old.
print(f"{first_name} likes {sport} and is {age} years old.")

#Float (decimal numbers)
gpa = 1.89
print(f"Unfortunatley, {first_name} has a gpa of {gpa}.")

# booleans (True or False)
allowed_to_play = False
print(f" {first_name} is allowed to play? {allowed_to_play}")

#demo of abn if statement!
if allowed_to_play:
    print(f"{first_name} is allowed to play! Huzzah!")
else:
    print(f"{first_name} cannot play. what a bum.") 


print("my name is \"bob\" ")
print_triangle = True 
if print_triangle:
    print("   ^")
    print("  / \\")
    print(" /   \\")
    print("/_____\\") 
else: 
    print(" _______")
    print("|       |")
    print("|       |")
    print("|_______|")