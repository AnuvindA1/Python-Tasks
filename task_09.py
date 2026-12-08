# Find the largest digit in a number.
# Input:294816 Output:9

num = int(input("Enter a number: "))

largest = 0

while num > 0:

    digit = num % 10

    if digit > largest:
    
        largest = digit

    num = num // 10

print("Largest digit =", largest)