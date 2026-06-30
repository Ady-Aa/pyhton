#write a program to find the largest of four numbers entered by the user.

# num1 = int(input("Enter the first number: "))
# num2 = int(input("Enter the second number: "))    
# num3 = int(input("Enter the third number: "))
# num4 = int(input("Enter the fourth number: "))

# if (num1 > num2) and (num1 > num3) and (num1 > num4):
#     print("The largest number is first:", num1)
# elif (num2 > num1) and (num2 > num3) and (num2 > num4):
#     print("The largest number is second:", num2)       
# elif (num3 > num1) and (num3 > num2) and (num3 > num4):
#     print("The largest number is third:", num3)
# else:    print("The largest number is fourth:", num4)




#2 
s1 = int(input("Fisrt Subject Marks : "))
s2 = int(input("Second Subject Marks : "))
s3 = int(input("Third Subject Marks : "))

if (s1 >= 40 and s2 >= 40 and s3 >= 40): 
    print("Passed in Subject")
else: 
    print("Failed")
    
totalPercantage = ((s1 + s2 + s3) * 100) / 300

if(totalPercantage >= 33): 
    print("Student has passed", totalPercantage)
else: 
    print ("He Failed")