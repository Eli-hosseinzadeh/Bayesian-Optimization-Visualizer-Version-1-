from skopt import gp_minimize
from skopt.plots import plot_convergence
import matplotlib.pyplot as plt
import numpy as np

# This is our "mystery" function - imagine it's the result of a real experiment
# In the real world, this could be the result of a chemistry experiment
# or even an economic indicator like inflation
def objective_function(x):
    x = x[0]
    return (x - 2) ** 2 * np.sin(x * 3) + x

# Run Bayesian optimization
# We're searching for the minimum value of the function in the range -5 to 10
result = gp_minimize(
    objective_function,      # the function we want to minimize
    [(-5.0, 10.0)],           # search range
    n_calls=20,               # how many times the algorithm is allowed to try
    random_state=42           # so the result is the same every time
)

print(f"Best point found: x = {result.x[0]:.3f}")
print(f"Minimum value: {result.fun:.3f}")

# Plot the convergence graph - shows how the algorithm improved step by step
plot_convergence(result)
plt.savefig("convergence.png")
print("Plot saved: convergence.png")

# Print all the points the algorithm tried
print("\nAll points tried:")
for i, (x_val, y_val) in enumerate(zip(result.x_iters, result.func_vals)):
    print(f"  Step {i+1}: x={x_val[0]:.3f} -> result={y_val:.3f}")