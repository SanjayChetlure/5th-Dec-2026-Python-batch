print("-----Ex3: Class variable------")

class Sample4:

    num1=10         #class variable
    num2=20         #class variable

    @staticmethod
    def m1():
        add = Sample4.num1 + Sample4.num2           #className.variableName
        print(add)

    def m2(self):                                   #className.variableName
        mult = Sample4.num1 * Sample4.num2
        print(mult)


Sample4.m1()

print("----")

s4=Sample4()
s4.m2()





