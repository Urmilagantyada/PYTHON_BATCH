class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks
    def is_passed(self):
        return self.marks>40
std1=Student("urmila",33)
std2=Student("Sravani",55)

if std1.is_passed():
    print("Passed")
else:
    print("Failed")
if std2.is_passed():
    print("Passed")
else:
    print("Failed")

