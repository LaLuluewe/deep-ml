import numpy as np

def poly_term_derivative(c: float, x: float, n: float) -> float:
    # Your code here
    if n == 1:
        return c
    else:
        return (1.0 *c * n * (x ** (n - 1)))
