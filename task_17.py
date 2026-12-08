# Print the frequency of every element in a list without using a dictionary.
# Input:[2,3,2,4,3,2]

numbers = [2, 3, 2, 4, 3, 2]

visited = []

for i in numbers:

    if i not in visited:
    
        count = 0
    
        for j in numbers:
    
            if i == j:
    
                count += 1
    
        print(i, ":", count)
    
        visited.append(i)