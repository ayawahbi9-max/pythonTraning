def grade_calculator(grade):
    if grade < 55:
        print(f"grade: {grade}, failed")
        return grade
    elif grade >= 55 and grade < 90:
        new_grade = grade + 10
        print(f"grade: {new_grade}, normal")
        return new_grade
    elif grade >= 90:
        new_grade_excellent = grade + 15
        print(f"grade: {new_grade_excellent}, excellent")
        return new_grade_excellent

def average(grades):
    av_grades = 0
    for grade in grades:
        av_grades += grade
    return av_grades / len(grades)



new_grades = []

grades = [33, 96, 67, 55]

for grade in grades:
    new_grade = grade_calculator(grade)
    new_grades.append(new_grade)

print("final average:", average(new_grades))
print("end")