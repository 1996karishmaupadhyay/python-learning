class Animal:
    legs=4
    def __init__(self,name,age):
        self.name=name
        self.age=age
    def __str__(self):
        return f"Animal name is {self.name} and age is {self.age}"

#Animal1=Animal()
#print(Animal1.legs)
Animal2=Animal("nino",7)
print(Animal2)
print(Animal2.name)