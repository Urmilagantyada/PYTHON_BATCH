class Car:
    wheels=4
    def __init__(self,milage):
        self.milage=milage
    def display_spaces(self):
        print(f"milage:{self.milage},wheels:{Car.wheels}")
    @classmethod
    def change_wheels(cls,new_wheels):
        cls.wheels=new_wheels
car1=Car(100)
car2=Car(300)
car1.display_spaces()
car2.display_spaces()
Car.change_wheels(6)
car1.display_spaces()
car2.display_spaces()



