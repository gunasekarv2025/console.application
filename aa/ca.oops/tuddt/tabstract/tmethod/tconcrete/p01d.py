#concrete method

from abc import ABC, abstractmethod

class Drinks(ABC):
    @abstractmethod
    def uCategories(self):
        print("Drink categories: Hot, Cool and Soft")
        return
class Hot(Drinks):
    def uCategories(self):
        super().uCategories()
        print("Hot drinks: Coffee, Tea and Milk")
        return

obj=Hot()
obj.uCategories()

'''
output:
------
Drink categories: Hot, Cool and Soft
Hot drinks: Coffee, Tea and Milk
'''
