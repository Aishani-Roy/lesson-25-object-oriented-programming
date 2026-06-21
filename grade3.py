class student:
    school="nps"
    def __init__(self,n,a,g):
        self.name=n
        self.age=a
        self.grade=g
obj1=student("aishani",13,8)
obj2=student("anvi",12,8)
obj3=student("ahana",15,10)
print(obj1.name,"is",obj1.age,"years old and in grade",obj1.grade)
print(obj2.name,"is",obj2.age,"years old and in grade",obj2.grade)
print(obj3.name,"is",obj3.age,"years old and in grade",obj3.grade)
print(obj1.school)
print(obj2.school)
print(obj3.school)    