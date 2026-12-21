# import numpy as np 

def slice_me(family: list, start: int, end: int) -> list:
    tmp = len(family[0])
    for i in family:
        if len(i) != tmp:
            raise AssertionError("List in family must have the same size.")
    print(f"My shape is : ({len(family)}, {tmp})")
    family = family[start:end]
    print(f"My new shape is : ({len(family)}, {tmp})")
    return family
