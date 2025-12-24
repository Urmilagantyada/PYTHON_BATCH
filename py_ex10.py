# class Student:
#     passing_marks=40
#     def __init__(self,name,marks):
#         self.name=name
#         self.marks=marks
#     def result(self):
#         if self.marks>self.passing_marks:
#             print("Pass")
#             return
#         print("Fail")
#
#     @classmethod
#     def update_passing_marks(cls,new_marks):
#         cls.passing_marks=new_marks
#     @staticmethod
#     def grade_category(marks):
#         if marks >= 90:
#             return 'A'
#         elif marks >= 80:
#             return 'B'
#         else:
#             return 'C'
# s1=Student("urmila",50)
# s1.result()
# s1.grade_category(s1.marks)
# s2=Student("Nandi",30)
# s2.result()
# s2.update_passing_marks(60)
# s3=Student("Nandi",10)
# s3.grade_category(s3.marks)
#


class Student:
    passing_marks=40
    def __init__(self, name, marks):
        self.name=name
        self.marks=marks
    def result(self):
        if self.passing_marks>self.marks:
            print("Pass")
            return
        print("Fail")

    @classmethod
    def update_passing_marks(cls,new_passing_marks):
        cls.passing_marks=new_passing_marks
    @staticmethod
    def grade(marks):
        if marks>90:
            print("A")
        elif marks>=80:
            print("B")
        else:
            print("C")
s1=Student("Siddhu",90)
s1.result()#PASS
s1.grade(s1.marks)#B
s2=Student("Harsha",39)
s2.result()#FAIL
s2.update_passing_marks(50)
s3=Student("Ravi",80)
s3.grade(s3.marks)#B
