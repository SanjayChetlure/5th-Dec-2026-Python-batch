

class Sample1:

    def studentInfo(self):
        name="Ganesh"
        return name

    def add(self,num1, num2):
        num3=num1+num2
        return num3

    @staticmethod
    def getCollegeName():
        clgName="xyz"
        return clgName

    @staticmethod
    def mult(num1, num2):
        num3=num1*num2
        return num3



s1=Sample1()
sname=s1.studentInfo()
print(sname)
print("--")
print(s1.studentInfo())

print("--------")

num4=s1.add(10,12)
print(num4)
print("---")
print(s1.add(10,12))

print("----------------------------")

collegeName=Sample1.getCollegeName()
print(collegeName)
print("---")
print(Sample1.getCollegeName())


print("---------")

num5=Sample1.mult(8,4)
print(num5)
print("---")
print(Sample1.mult(8,4))


