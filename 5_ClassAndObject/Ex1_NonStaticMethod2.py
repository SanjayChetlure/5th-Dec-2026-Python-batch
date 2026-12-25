
print("----Ex: non-static method----")

class ArithmaticOp:

    def add(self,num1, num2):  #non-static method
        num3=num1+num2   #2+3=5
        print(num3)

    def sub(self,num1, num2):   #non-static method
        num3=num1-num2
        print(num3)

    def mult(self,num1, num2):   #non-static method
        num3=num1*num2
        print(num3)

    def div(self, num1, num2):   #non-static method
        num3=num1/num2
        print(num3)


#1: create object of class    objectName=className()
#2: method call -> objectName.methodName()

s1=ArithmaticOp()
s1.add(2,3)
s1.sub(3,4)
s1.mult(8,9)
s1.div(6,2)



