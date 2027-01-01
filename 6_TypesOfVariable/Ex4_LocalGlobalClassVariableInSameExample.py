print("----Ex4: All types of variables in same example------")

num1=10             #global variable

def f1():
    num2=20         #local variable
    print(num1+num2)

f1()
print("---------")


class Sample4:
    num3=30        #class variable

    @staticmethod
    def m1():
        num4=40
        print(num1 + Sample4.num3 + num4)


    def m2(self):
        num5=50
        print(num1 * Sample4.num3 * num5)


Sample4.m1()
print("--")
s4=Sample4()
s4.m2()




