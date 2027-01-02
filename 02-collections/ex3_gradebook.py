gradebook = {"Romel":[70,65,90], "Shane":[90,85,95], "Sebas":[80,75,95]}
students_average = []
top_average = 0
best_student = {}

for name in gradebook:
    average = (sum(gradebook[name]) / len(gradebook[name]))
    student_average = (name, average)
    students_average.append(student_average)
    print(f"{name}:{round(average)}%")

for name in students_average:
    if name[1] > top_average:
        top_average = name[1]
        best_student = name

print(f"Top Student is {best_student[0]} with a grade average {round(best_student[1])}%")