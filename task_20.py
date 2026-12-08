# Given a dictionary of student names and marks, print the student with the highest
# mark.
# students={Rahul:82, Anu:91, Arjun:78, Meera:95} Output:Meera

students={"Rahul":82, "Anu":91, "Arjun":78, "Meera":95}

highest = 0

top = " "

for i in students:

    name = students.get(i)

    marks = students.get(i)

    if highest < marks:

        highest = marks

        top = i
        
print(top)