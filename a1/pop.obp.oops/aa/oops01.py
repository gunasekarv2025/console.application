class AddDerived(AddBase):

    def show(self):
        print(f"{self.fno} + {self.sno}={self.fno + self.sno}")

obj=AddDerived()
obj.readFirstNumber()
obj.readSecondNumber()
obj.show()
