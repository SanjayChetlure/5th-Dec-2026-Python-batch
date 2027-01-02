
print("----Ex1: Default Constructor-----")


class Demo1:

    #default constructor
    #use -> copy all the members of class into object

    # def __init__(self):
    #     constructor body

    def m1(self):
        print("running non-static method m1")

    def m2(self):
        print("running non-static method m2")


d1=Demo1()
d1.m1()
d1.m2()

#1: d1:  objectName  -> to identify/refer object
#2: Demo1() :  className()  ->  constructor call -> copy all the members of class into object






print("-----Example of default constructor with static method-------")


class Demo2:

   @staticmethod
   def m2():
       print("running static method")


Demo2.m2()
