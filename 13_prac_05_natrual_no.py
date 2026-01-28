## Program to find sum of first n natural numbers using while loop


# n = int(input("Enter a number: "))
# sum = 0
# i = 1
# while i<=n:
#     sum = sum + i
#     i += 1
# print("Sum of first", n, "natural numbers is: ", sum)


## Program to find sum of first n natural numbers using for loop

n = int(input("Enter a number: "))

sum = 0

for i in range(1, n+1):
    sum = sum + i
print("Sum of first", n,"natural numbers is: ", sum)