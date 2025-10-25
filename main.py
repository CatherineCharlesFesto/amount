#Write a program to create a base class that consists of two functions - one to display a value, and another function is an abstract method. Next, create a subclass that consists of a method similar to the abstract method. Finally, showcase how Abstraction is being implemented in this example.
from abc import ABC, abstractmethod
class BaseClass(ABC):
    def display_value(self,value):
        print("The value is:", value)

    @abstractmethod
    def display1(self,value):
        print("The value in abstract method is:", value)

class Subclass(BaseClass):
    def display1(self,value):
        print("The value in subclass method is:", value)
object2=Subclass()
object2.display1("Eliora")