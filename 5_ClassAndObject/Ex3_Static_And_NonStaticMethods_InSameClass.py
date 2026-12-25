print("----Ex3: static & non-static method----")


class Demo5:

    def m1(self):                #non static method- without parameter
        print("non-static method m1")

    def squareOfNum(self,num1):   #non- static method -with parameter
        print("non-static method squareOfNum")
        print(num1*num1)


    @staticmethod
    def m2():
        print("static method m2")

    @staticmethod
    def cubeOfNum(num1):
        print(num1*num1*num1)


s1=Demo5()
s1.m1()
s1.squareOfNum(3)

Demo5.m2()
Demo5.cubeOfNum(4)

