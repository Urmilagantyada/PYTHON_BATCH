class MathOps:
    @staticmethod
    def is_even(num):
        return num%2==0

print(MathOps.is_even(13))
print(MathOps.is_even(12))
obj=MathOps()
print(obj.is_even(2))