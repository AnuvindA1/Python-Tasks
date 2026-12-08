# Merge two lists without duplicates.
# list1=[1,2,3,4], list2=[3,4,5,6] Output:[1,2,3,4,5,6]

list1 = [1, 2, 3, 4]

list2 = [3, 4, 5, 6]

result = []

for item in list1:

    if item not in result:

        result.append(item)

for item in list2:

    if item not in result:

        result.append(item)

print(result)