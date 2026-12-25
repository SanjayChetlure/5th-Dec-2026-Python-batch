print("------Ex2: Example of static method-------")


class Demo4:

    @staticmethod
    def m1():
        print("Running static method m1")

    @staticmethod
    def m2():
        print("Running static method m2")

    @staticmethod
    def squareOfNum(num):
        print(num*num)

    @staticmethod
    def add(num1, num2):
        print(num1+num2)

#To call static methods of class
#   className.methodName()

Demo4.m1()
Demo4.m2()
Demo4.m2()
Demo4.squareOfNum(4)
Demo4.add(2,3)

print("------------")

class ArithmaticOp:

    @staticmethod
    def add(num1, num2):
        print(num1+num2)

    @staticmethod
    def sub(num1, num2):
        print(num1 - num2)

    @staticmethod
    def mult(num1, num2):
        print(num1 * num2)

    @staticmethod
    def div(num1, num2):
        print(num1 / num2)


ArithmaticOp.add(7,9)
ArithmaticOp.sub(24,18)
ArithmaticOp.mult(6,2)
ArithmaticOp.div(20,2)