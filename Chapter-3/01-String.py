name = "Aaditya"

nameshort = name[0:3] # start from 0 and end at 3 but not include 3
print(nameshort)

namelenght = len(name)
print(namelenght)




# Negative Slicing

name01 = "Ankit"
print(name01[-4:-1])

# Skip value
name02 = "Aaditya"
print(name02[0:7:2]) # start from 0 and end at 7 but not include 7 and skip 2 value



# String Funtions

name03 = "aaditya"
print(name03.endswith("aas")) # check the string end with "a"
print(name03.startswith("A")) # check the string start with "A"
print(name03.capitalize()) # capitalize the first letter of the string
print(name03.count("a")) # count the number of "a" in the string
print(name03.replace("a", "A")) # replace "a" with "A"
print(name03.upper()) # convert to upper case
print(name03.lower()) # convert to lower case