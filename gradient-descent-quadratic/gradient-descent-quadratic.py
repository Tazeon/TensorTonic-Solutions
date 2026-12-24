def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    f_diff = (2*x0*a) + b
    x = 0
    for i in range(steps):
        x0 = x0 - (lr*((2*x0*a) + b))
    return x0
    