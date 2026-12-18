from Array2D import slice_me

if __name__ == "__main__":
    family = [[1.80, 78.4],
        [2.15, 102.7],
        [2.10, 98.5],
        [1.88, 75.2]]
    try:
        print(slice_me(family, 0, 2))
        print("-----")
        print(slice_me(family, 1, -2))
        print("-----")
        print(slice_me(5, 1, -2))
    except AssertionError as e:
        print("AssertionError : ", e)
    except ValueError as e :
        print("ValueError: ", e)
    except:
        print("Error")