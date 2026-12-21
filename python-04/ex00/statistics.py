from math import sqrt

def mean(args):
    return int(sum(args, 0)) / len(args)

def median(args):
    return args[len(args) // 2]

def quartile(args):
    args = tuple(sorted(args))
    return [args[int((len(args) + 3) // 4) - 1], args[int((3 * len(args) + 1) // 4) - 1]]

def var(args):
    tmp = mean(args)
    return mean([(i - tmp)**2 for i in args])

def std(args):
    return sqrt(var(args))

def ft_statistics(*args, **kwargs) -> None:
    for elem in kwargs.values():
        try:
            if elem == "mean":
                print(f"mean: {mean(args)}")
            elif elem == "median":
                print(f"median: {median(args)}")
            elif elem == "quartile":
                print(f"quartile: {quartile(args)}")
            elif elem == "std":
                print(f"std: {std(args)}")
            elif elem == "var":
                print(f"var: {var(args)}")
        except:
            print("ERROR")