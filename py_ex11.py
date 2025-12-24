class Course:
    total_students=0
    def __init__(self,name):
        self.name=name
    @classmethod
    def enroll(cls):
        cls.total_students+=1
    @classmethod
    def show_total(cls):
        return cls.total_students
    def check(marks):
        if marks>40:
            return True
c1=Course("Python")
c1.enroll()
print(c1.show_total())
c2=Course("java")
c2.enroll()
print(c2.show_total())
print(c1.total_students)
print(c2.total_students)

