list = ["Apple", "Orange", 5, 354.45, True, "Aaditya"] # List can contain different types of data and it is not sameas array in other programming languages
print(list[1][2]) # Printing the list

list[1] = "Mango"   # Changing the value of the list at index 1 to "Mango" and it is mutable
print(list[1:4]) # Printing the list from index 1 to 3 (4 is not included) and it is called slicing of the list same as string slicing

list01 = [5, 3, 8, 1, 2] # List of integers
list01.sort() # Sorting the list in ascending order and it will give error because the list contains different types of data and it cannot be sorted
print(list01) # Printing the sorted 

list01.remove(3) # Removing the value 3 from the list and it will give error because the list contains different types of data and it cannot be removed
print(list01) # Printing the list after removing the value 3