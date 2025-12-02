# Write a program that prints the sum
#  of first n natural numbers.
# For example, if n = 5, then output
#  should be 1 + 2 + 3 + 4 + 5 = 15.
# (Hint: Keep a running total inside the loop.)
sum = 0
n= int(input("Enter a natural number: "))
for i in range(1 , n+1):
    sum += i
print("The sum of first", n, "natural numbers is:", sum)