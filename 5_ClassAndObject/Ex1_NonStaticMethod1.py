
# Syntax of class
# classKeyword className:
#     classBody (methods, variables, constructor)

    #method syntax
    # def methodName(self):
    #     methodBody

class Demo1:

    # non-static method
    def m1(self):    #method without parameter
        print("running method m1")

    # non-static method
    def m2(self):
        print("running method m2")

#to call non-static method of class
#1: create object of class
    # objectName=className()
#2: method call
    # objectName.methodName()

d1=Demo1()     #object creation
d1.m1()
d1.m2()
d1.m2()

# d1 -> objectName(user defined)  -> to refer/identify object
# Demo1() -> className()  -> constructor -> copy all the members of class into object

print("---")

d2=Demo1()
d2.m1()
d2.m2()


print("-------------------------------")



class Demo2:

    #non-static
    def add(self):   #without parameterize
        num1=10
        num2=20
        num3=num1+num2
        print(num3)

    #non-static method
    def mult(self,num1, num2):  #method with 2 parameter
        num3=num1*num2
        print(num3)


d3=Demo2()
d3.add()
d3.mult(2,3)

print("---")

d4=Demo2()
d4.add()
d4.mult(5,8)





















