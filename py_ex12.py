class Employee:
    company_name="cvcorp"
    increment=10
    def __init__(self,name,salary):
        self.name = name
        self.salary = salary
    @classmethod
    def update_salary(self,new_salary):
        self.salary = new_salary
    def get_salary(self):
        return self.salary
    @staticmethod
    def check(salary):
        if salary>50000:
            print("Rich Guy")
        else:
            print("Poor Guy")
e1=Employee("Ravi",10000)
print(e1.get_salary())


