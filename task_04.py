#  Find the sum of all even numbers between two given numbers.
# Input: 10 20 Output: 90

start = int(input("Enter first number: "))

end = int(input("Enter second number: "))

sum = 0

for i in range(start, end + 1):

    if i % 2 == 0:

        sum = sum + i

print("Sum =", sum)