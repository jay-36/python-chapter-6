# Write a program to print this pattern using a while loop:
# *
# * *
# * * *
# * * * *
# (Hint: use one while loop and string 
#  multiplication like '*' * count)
n = int(input("Enter the number of rows: "))
i = 1
while i <= n:
    print("* "*i)
    i += 1
