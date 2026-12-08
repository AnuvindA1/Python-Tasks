# Check whether a number is a palindrome.
# Input:121 Output:Palindrome

num = int(input("Enter a number: "))

temp = num

reverse = 0

while num > 0:

    digit = num % 10

    reverse = reverse * 10 + digit

    num = num // 10

if temp == reverse:
   
    print("Palindrome")

else:

    print("Not Palindrome")