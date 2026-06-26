class dog:
    scientific_name="Canis lupus familiaris"
    def __init__(self,b,n,g):
        self.breed=b
        self.age=n
        self.gender=g
obj1=dog("pomeranian",3,"male")
obj2=dog("poodle",5,"female")
obj3=dog("retriever",2,"female")
print("the dog is a",obj1.breed,"and is",obj1.age,"years old whic is",obj1.gender)        
print("the dog is a",obj2.breed,"and is",obj2.age,"years old whic is",obj2.gender)
print("the dog is a",obj3.breed,"and is",obj3.age,"years old whic is",obj3.gender)