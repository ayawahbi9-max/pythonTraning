from student_traning_ex.lecture import Lecturer
from student_traning_ex.student import Student

Student_1 = Student("john", 66)
Student_2 = Student("mary", 55)
Lecturer_1 = Lecturer("mark", "math")
grades_1 = [80, 90, 85]
grades_2 = [95, 88, 92]

avg_1 = Student_1.average_calc(grades_1)
avg_2 = Student_2.average_calc(grades_2)

print(f"{Student_1.name}'s average: {avg_1:.2f}")
print(f"{Student_2.name}'s average: {avg_2:.2f}")

course_avg = Lecturer_1.avg_course(avg_1, avg_2)
print(f"{Lecturer_1.subject} course average (by {Lecturer_1.name}): {course_avg:.2f}")