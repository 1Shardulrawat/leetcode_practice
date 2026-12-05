#  Abstraction
###  Abstraction is an OOP concept that hides internal implementation details and shows only the essential features to the user.

### In simple words: We focus on what an object does, not how it does it.
###  How We Can Achive  Abstarction in python
## 1. Abstarct Class ==>  A class that can not be instantiated or that means for an abstract class we cannt create  the object of this class.

## 2. Abstract Method ==>  Abstract  method just because it can not be accessed  by the object of the abstract class itself  thats why we have to call this abstact method in our child class  and the implementation of abstract method is not provided in abstract class but it must be provided inside  the abstract class but must be provided in the child class
from abc import ABC ,abstractmethod


class Vehicle  (ABC) :
    @abstractmethod
    def start (self):
        pass
    
    @abstractmethod
    def stop(self):
        pass
    
class Car (Vehicle):
    def  start(self):
        print("It start with a key")
    
    def stop(self):
        print("Car stop with break paddle")


class Electric_Scooter (Vehicle):
    def  start(self):
        print("It start with a Kick")
        
    def stop(self):
        print("Car stop with break Handle")
car = Car()
car.start()
scooter = Electric_Scooter()
scooter.stop()
Vehicle1 = Vehicle()
