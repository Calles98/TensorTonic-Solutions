def gradient_descent_quadratic(a: float, b: float, c: float, x0: float, lr: float, steps: int) -> float:
    """
    Returns the final scalar x after the requested iterations.
    """
    # Write code here
    current_step = 0
    while current_step < steps:
        x0 = float(x0 - lr * ((2 * a * x0) + b))
        current_step += 1
        

    return x0
    