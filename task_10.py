# Count how many digits are divisible by 3.
# Input:123456789 Output:3

num = int(input("Enter a number: "))

count = 0

while num > 0:

    digit = num % 10

    if digit % 3 == 0:
    
        count = count + 1

    num = num // 10

print("Count =", count)