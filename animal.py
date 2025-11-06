class Animal:
 def _init_ (self, name):
   self.name = name
 def eat(self):
   print(f"{self.name} Is eating.")
class Dog(Animal):
 def bark(self):
   print(f"(self.name) Is barking.")
class Cat(Animal):
 def meow(self):
   print(f"(self.name) Is meowing.")
dog = Dog("Buddy")
cat =Cat("Whiskers")
dog.eat()
dog.bark()
cat.eat()
cat.meow()
