students = {
    "Akshay": [80, 75, 90],
    "Mayank": [80, 75, 70],
    "Atul": [90, 92, 88]
}

for name ,marks in students.items():
    total = sum(marks)
    average = total/len(marks)

    if average >= 90:
        grade = "A+"

    elif average >= 80:
        grade = "A"

    elif average >= 70:
        grade = "B"

    elif average >= 55:
        grade = "C"

    else:
        grade = "Fail"

    print(name, "total=",total,"average=",round(average,2),"grade=",grade)