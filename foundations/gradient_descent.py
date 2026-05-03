class Solution:
    def get_minimizer(self, iterations: int, learning_rate: float, init: int) -> float:
        # Objective function: f(x) = x^2
        # Derivative:         f'(x) = 2x
        # Update rule:        x = x - learning_rate * f'(x)
        # Round final answer to 5 decimal places
        iter = iterations
        x_old = init
        x_new = x_old
        while iter > 0:
            x_old = x_new
            der_f = 2 * x_old
            x_new = x_old - learning_rate * der_f
            iter -= 1
        
        return round(x_new, 5)
