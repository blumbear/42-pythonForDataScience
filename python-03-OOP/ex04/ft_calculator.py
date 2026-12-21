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
    
    # decorator
    def dotproduct(V1: list[float], V2: list[float]) -> None:
        print(sum([V1[x] * V2[x] for x in range(len(V1))]))

    # decorator
    def add_vec(V1: list[float], V2: list[float]) -> None:
        print([float(V1[0] + V2[0]), float(V1[1] + V2[1]), float(V1[2] + V2[2])])

    # decorator
    def sous_vec(V1: list[float], V2: list[float]) -> None:
        print([float(V1[0] - V2[0]), float(V1[1] - V2[1]), float(V1[2] - V2[2])])
        
