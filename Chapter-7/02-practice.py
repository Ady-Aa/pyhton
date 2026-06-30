''''

# 1

i = 0

for i in range(1, 11, 3):
    i = i * 2
    print(i)

#2
l = ["Aaditya", "Ankit", "Somya", "Satyarth", "Shivam", "Satyarth"]

i = 0
for i in l:
    print("Hello " + i)

#3
k = 1
while k < 10:
    k = k * 2
    print(k)


#4
# Write a program to check if a number is prime or not.
p = int(input("Enter a number: "))
i = 1
if p <= 1:
    print(p, "is not a prime number")
else:
    for i in range(2, p ):
        if p % i == 0:
            print(p, "is not a prime number")
            break
    else:
        print(p, "is a prime number")



# sum of first n natural numbers
n = int(input("Enter a number: "))
i = 0
sum = 0
while (i <= n):
   sum = sum + i
   i += 1
print("Sum of numbers from 0 to", n, "is", sum)


# factorial of a number

n = int(input("Enter a number: "))
i = 1
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print("Factorial of", n, "is", fact)

'''



#Print star patterns

'''

n = int(input("Enter a number: "))
 
i = 1
for i in range(1, n + 1):
    print(" "* (n-i), end="")
    print("*" * (2*i-1), end="")
    print("")

'''


#   Write a program to print the following pattern:
'''

***
* *
***

'''
#code
"""

n = int(input("Enter a number: "))
 
i = 1
for i in range(1, n + 1):
    if i == 1 or i == n:
        print("*" * n)
    else:
        print("*" + " " * (n-2) + "*", end="")
        print("")

"""


# 
n = int(input("Enter a number: "))
 
for i in range(1, 11):
    print(f" {n} x {11 -1} = {n * (11 -i)}")


