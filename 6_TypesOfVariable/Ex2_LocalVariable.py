print("------Ex2: local variable--------")


def f1():
    num1=10                   #local variable
    num2=20                   #local variable
    print(num1+num2)


def f2():
    num3=30                    #local variable
    print(num3*num3)
    # print(num1)

def f3(num4):                  #local variable
    print(num4*num4*num4)
    # print(num1)

f1()
f2()
f3(10)

print("------")


class Sample3:

    @staticmethod
    def m1():
        num5=10             #local variable
        num6=20             #local variable
        print(num5-num6)

    @staticmethod
    def m2(num7):           #local variable
        print(num7*num7)
        # print(num5)


    def m3(self):
        num8=4              #local variable
        num9=5              #local variable
        print(num8/num9)

    def m4(self, s1):       #local variable
        print("Name: ",s1)
        # print(num8)


Sample3.m1()
Sample3.m2(8)

print("--")

s3=Sample3()
s3.m3()
s3.m4("Vaibhav")