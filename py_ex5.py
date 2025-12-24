class Temperature:
    def __init__(self,celsius):
        self.celsius=celsius
    @staticmethod
    def to_farenheit(celsius):
        return (celsius*9/5)+32
    def show_conversion(self):
        farenheit=Temperature.to_farenheit(self.celsius)
        print(f"{self.celsius}={farenheit}")

temp1=Temperature(10)
temp1.show_conversion()
temp2=Temperature(2)
temp2.show_conversion()



