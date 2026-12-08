
import numpy as np
import matplotlib.pyplot as plt

def cost(x):
    return x**2 - 8*x + 20

def first(x):
    return 2*x - 8

def second(x):
    return 2

x = float(input("Enter initial guess: "))
tolerance = 1e-6
iterations = 0
while iterations < 100:
    x_new = x - first(x) / second(x)
    
    iterations += 1
    if abs(x_new - x) < tolerance:
        x = x_new
        break
    x = x_new
print("Iterations:", iterations)
print("Optimal production quantity:", round(x, 4))
print("Minimum cost:", round(cost(x), 4))

# Plotting
X = np.linspace(-2, 10, 100)
plt.plot(X, cost(X), label="Cost Function")
plt.scatter(x, cost(x), color='red', label="Minimum Cost")
plt.xlabel("Production Quantity")
plt.ylabel("Cost")
plt.title("Newton's Method Optimization")
plt.legend()
plt.grid()
plt.savefig("newton_optimization.png")
plt.show()
