# abstract (base) class or abstract method

from abc import ABC, abstractmethod

class Drinks(ABC):
    @abstractmethod
    def uCategories(self):
        pass
    
class Hot(Drinks):
    def uCategories(self):
        print("Hot drinks: Coffee, Tea and Milk")
        return

class Cool(Drinks):
    def uCategories(self):
        print("Cool drinks: 7Up, Pepsi and Coke")
        return

class Soft(Drinks):
    def uCategories(self):
        print("Soft drinks: Orange, Mango and Apple juices")
        return

obj=Hot()
obj.uCategories()

obj=Cool()
obj.uCategories()

obj=Soft()
'''
output:
------
Hot drinks: Coffee, Tea and Milk
Cool drinks: 7Up, Pepsi and Coke
'''
