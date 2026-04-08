student_mark=[]

for count in range(4):
    mark =int(input("student marks :"))  #convert to int
    student_mark.append(mark)

total=0

for i in range(len(student_mark)) :
    total = total + student_mark[i]

print(total)

maximum_mark =   student_mark[0]

for i in range(len(student_mark)) :
    if student_mark[i] > maximum_mark:
        maximum_mark = student_mark [i]
        

print("Maximum mark:", maximum_mark)









