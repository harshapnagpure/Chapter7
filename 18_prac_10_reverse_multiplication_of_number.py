#  write a program to print multiplication table of n using for loop in reversed order.
##using for loop
n = int(input("Enter a number: "))

for i in range(10, 0, -1):
    print(n, "x", i, "=", n * i)

#using while loop
n = int(input("Enter a number: "))

i = 10
while i >= 1:
    print(n, "x", i, "=", n * i)
    i = i - 1

