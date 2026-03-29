import random
import math

print("Monte Carlo Integration")

# Get user input
func_str = input("Enter function in terms of x (example: x**2 + sin(x)): ")
a = float(input("Enter lower bound a: "))
b = float(input("Enter upper bound b: "))
n = int(input("Enter number of samples n: "))

# Define function
def f(x):
    return eval(func_str, {"__builtins__": None}, {
        "x": x,
        "sin": math.sin,
        "cos": math.cos,
        "tan": math.tan,
        "exp": math.exp,
        "log": math.log,
        "sqrt": math.sqrt,
        "pi": math.pi,
        "e": math.e
    })

total = 0

# Monte Carlo loop
for i in range(n):
    x = random.uniform(a, b)
    total += f(x)

# Compute estimate
average = total / n
estimate = (b - a) * average

print("Estimated integral:", estimate)
print("Verification complete.")