def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    c = 0
    for i in range(0,len(b)):
        c += abs(a[i] - b[i])**2
    return c**0.5
