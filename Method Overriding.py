class Animal:
    def sound(self):
        print("Animal sound")

class Dog(Animal):
    def sound(self, name):
        self.name = name
        print(f"Name of dog is {self.name}")

d = Dog()
d.sound("Bruno")

a = Animal()
a.sound()
