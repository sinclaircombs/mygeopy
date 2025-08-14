import numbers

def hypot(a: float, b: float): 
    if not (isinstance(a, numbers.Real)) and isinstance(b, numbers.Real):
        raise TypeError("`a` and `b` must be real")
    if a < 0 or b < 0: 
        raise ValueError("`a` and `b` must be positive")

    return (a**2 + b**2)**0.5