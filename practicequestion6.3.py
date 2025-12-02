# Write a program to print all even 
# numbers between 1 and 50 using a while loop.
# (Hint: Use the modulus operator % to check for even numbers.)
i = 1
while i < 51:
    if i % 2 == 0:
        print(i)
        i += 1
    else:
        i += 1