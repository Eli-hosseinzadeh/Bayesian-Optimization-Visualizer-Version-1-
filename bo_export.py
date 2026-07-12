from skopt import gp_minimize
import numpy as np
import json

# Same mystery function as before
def objective_function(x):
    x = x[0]
    return (x - 2) ** 2 * np.sin(x * 3) + x

# Run the optimization
result = gp_minimize(
    objective_function,
    [(-5.0, 10.0)],
    n_calls=20,
    random_state=42
)

# Build a list of steps, each with position, result, and order
steps = []
for i, (x_val, y_val) in enumerate(zip(result.x_iters, result.func_vals)):
    steps.append({
        "step": i + 1,
        "x": round(x_val[0], 4),
        "y": round(float(y_val), 4)
    })

# Save everything to a JSON file
data = {
    "best_x": round(result.x[0], 4),
    "best_y": round(result.fun, 4),
    "search_range": [-5.0, 10.0],
    "steps": steps
}

with open("bo_data.json", "w") as f:
    json.dump(data, f, indent=2)

print("Data exported to bo_data.json")
print(f"Best point: x={data['best_x']}, y={data['best_y']}")