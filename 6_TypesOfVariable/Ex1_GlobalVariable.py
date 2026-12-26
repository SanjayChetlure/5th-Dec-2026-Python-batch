

num1=10    #global variable
num2=20    #global variable

def f1():
    print(num1+num2)

def f2():
    print(num1*num2)


class Sample2:
    def m1(self):
        print(num1-num2)

    @staticmethod
    def m2():
        print(num1/num2)


f1()
f2()

s2=Sample2()
s2.m1()

Sample2.m2()


