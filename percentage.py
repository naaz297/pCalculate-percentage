class Student:
    def __init__(self,phy,chem,math):
        self.phy=phy
        self.chem=chem
        self.math=math
        self.percentage=str((self.phy+self.chem+self.math)/3)+"%"
    def calcPercentage(self):
        self.percentage=str((self.phy+self.chem+self.math)/3)+"%"
stu=Student(98,97,99)
print(stu.percentage)
stu.phy=86
print(stu.phy)
stu.calcPercentage()
print(stu.percentage)
