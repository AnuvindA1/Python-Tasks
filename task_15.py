#  Count occurrences of a given character without count().

text = input("Enter a string: ")

ch = input("Enter the character to count: ")

count = 0

for i in text:

    if i == ch:

        count += 1

print("Occurrences =", count)