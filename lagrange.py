import numpy as np
import matplotlib.pyplot as plt
from sympy import symbols, simplify

def lagrange_interpolation(x, y):
    n = len(x)
    polynomial = 0
    X = symbols('x')
    for i in range(n):
        numerator = 1
        denominator = 1
        for j in range(n):
            if j != i:
                numerator *= (X - x[j])
                denominator *= (x[i] - x[j])
        term = numerator / denominator
        polynomial += y[i] * term
    return polynomial

# Input x and y values
x = input("Enter x values (comma-separated): ").split(',')
y = input("Enter y values (comma-separated): ").split(',')

# Convert input to float arrays
x = [int(val) for val in x]
y = [int(val) for val in y]

# Prompt user for interpolation value
interpolation_value = float(input("Enter the interpolation value for x: "))

# Cálculo del polinomio de interpolación
polynomial = lagrange_interpolation(x, y)
simplified_polynomial = simplify(polynomial)

# Polinomio simplificado
print("Polinomio de interpolación de Lagrange:")
print(polynomial)
# Evaluate the polynomial at the interpolation value
interpolated_value = polynomial.subs('x', interpolation_value)

# Print the interpolated value
print(f"The interpolated value at x = {interpolation_value} is y = {interpolated_value}")

print("\nPolinomio simplificado:")
print(simplified_polynomial)

# Gráfica
X_vals = np.linspace(min(x), max(x), 100)
Y_vals = [polynomial.subs('x', val) for val in X_vals]
plt.plot(X_vals, Y_vals, label="Interpolación de Lagrange")
plt.scatter(x, y, color="red", label="Datos")
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()