student_info =[]

for count in range(3):
    name = input("Enter student name :")
    age = input(("Enter student age :"))  # convert to int
    record = (name,age)
    student_info.append(name)

print(student_info)

# assume frist student has maximum age
maximum_age = student_info[0][1]
max_name = student_info[0][0]

for i in range(len(student_info)) :
    if student_info[i][1] > maximum_age:
        maximum_age = student_info[i][1]
        max_name = student_info[i][0]

print("Maximum age and means:", maximum_age, max_name)




