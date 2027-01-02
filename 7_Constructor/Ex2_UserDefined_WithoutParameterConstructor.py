print("-----Ex2: User defined without parameter constructor-------")


class Demo3:

    #user defined without parameter constructor
    def __init__(self):
        print("Running user defined without parameter constructor")


    def m1(self):
        print("non-static method m1")

    def m2(self):
        print("non-static method m2")

d3=Demo3()
d3.m1()
d3.m2()






