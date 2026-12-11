import numpy as np

def dot_product(x: list, y: list) -> float:
    """
    Returns the dot product as a float.
    """
    prod = 1
    summ = 0
    for i,j in zip(x,y):
        prod = i * j
        summ += prod 
    return summ
        