class Student:
    total_students = 0
    pass_mark = 35

    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
        Student.total_students += 1

    def is_pass(self):
        return self.marks >= Student.pass_mark

    @classmethod
    def apply_curve(cls, percent):
        cls.pass_mark+= (cls.pass_mark * percent)/100

    def grade(self):
        if self.marks >= 90:
            return "A"
        elif self.marks >= 80:
            return "B"
        elif self.marks >= 70:
            return "C"
        elif self.marks >= 60:
            return "D"
        else:
            return "F"


s1 = Student("Urmila", 88)
s2 = Student("Ravi", 52)

Student.apply_curve(10)

print("Total Students =", Student.total_students)
print(s1.name, s1.marks, s1.is_pass(), s1.grade())
print(s2.name, s2.marks, s2.is_pass(), s2.grade())
