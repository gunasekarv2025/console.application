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


print(issubclass(Hot, Drinks))
print(isinstance(Hot(), Drinks))

'''
output:
------
True
True
'''
