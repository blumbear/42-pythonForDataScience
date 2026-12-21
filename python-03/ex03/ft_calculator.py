class calculator:
    #your code here
    def __init__(self, array: list = [1.0]):
        self.array = array

    def __add__(self, object) -> None:
        self.array = [elem + object for elem in self.array]
        print(self.array)
        
    def __mul__(self, object) -> None:
        self.array = [elem * object for elem in self.array]
        print(self.array)
        
    def __sub__(self, object) -> None:
        self.array = [elem - object for elem in self.array]
        print(self.array)
        
    def __truediv__(self, object) -> None:
        if object == 0:
            print("divide by 0 isn't possible") 
            return 
        self.array = [elem / object for elem in self.array]
        print(self.array)
        