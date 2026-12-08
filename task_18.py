#  Find the first non-repeating element in a list.
# Input:[2,3,4,2,3,5,6] Output:4

numbers = [2, 3, 4, 2, 3, 5, 6]

for i in numbers:

    count = 0

    for j in numbers:
    
        if i == j:
    
            count += 1

    if count == 1:
    
        print("First non-repeating element =", i)
    
        break