class Student:
     def __init__(self):
         self.name = "bhiku"
         self.age = 20

s = Student()
print(s.name)
print(s.age)




class Student:
    def __init__(self):
        self.name = "bhiku"
        self.__age = 20   

    def get_age(self):
        return self.__age

    def set_age(self, age):
        if age > 0:  
            self.__age = age
        else:
            print("Invalid age. Age must be positive.")

s = Student()
print(s.name)
print(s.get_age())   

s.set_age(25)        
print(s.get_age())

s.set_age(-5)       
print(s.get_age())
