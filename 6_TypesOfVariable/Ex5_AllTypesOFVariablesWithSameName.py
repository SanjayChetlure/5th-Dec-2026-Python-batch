print("--Ex5: All Types OF Variables With Same Name--")


num1=10           #global variable

def f1():
    num1=20                              #local variable
    print(num1 + globals()['num1'])       #20 + 10 = 30

f1()
print("--------")

class Sample5:
    num1=30        #class variable

    @staticmethod
    def m1():
        num1=40             #local variable
        print(num1 + Sample5.num1 + globals()['num1'])     # 40 + 30 + 10  = 80

    def m2(self):
        num1=50             #local variable
        print(num1 * Sample5.num1 * globals()['num1'])     # 50 * 30 * 10 = 15000



Sample5.m1()

print("---")

s5=Sample5()
s5.m2()

