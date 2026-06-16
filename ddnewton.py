import numpy as np
import matplotlib.pyplot as plt
import sympy as sp


def divided_difference(x, y):
    n = len(x)
    coeffs = y.copy()

    for j in range(1, n):
        for i in range(n-1, j-1, -1):
            coeffs[i] = (coeffs[i] - coeffs[i-1]) / (x[i] - x[i-j])

    x_sym = sp.symbols('x')
    polynomial = coeffs[0]

    for i in range(1, n):
        term = coeffs[i]
        for j in range(i):
            term *= (x_sym - x[j])
        polynomial += term

    return polynomial


# Ejemplo de uso
# Input x and y values
print("----- METODO DE INTERPOLACION DE NEWTON ----\n")
x = input("Ingresar los valores de 'x' (separados por coma): ").split(',')
y = input("Ingresar los valores de 'y' (separados por coma): ").split(',')

# Convert input to float arrays
x = [int(val) for val in x]
y = [int(val) for val in y]

interpolation_value = float(input("Enter the interpolation value for x: "))

polynomial = divided_difference(x, y)
simplified_polynomial = sp.simplify(polynomial)
print('Polinomio de Interpolación:')
print(polynomial)

interpolated_value = polynomial.subs('x', interpolation_value)

# Print the interpolated value
print(
    f"El valor de interpolacion en x = {interpolation_value} es y = {interpolated_value}")

print("\nPolinomio simplificado:")
print(simplified_polynomial)

X_vals = np.linspace(min(x), max(x), 100)
Y_vals = [polynomial.subs('x', val) for val in X_vals]
plt.plot(X_vals, Y_vals, label="Interpolación de Newton")
plt.scatter(x, y, color="red", label="Datos")
plt.xlabel('x')
plt.ylabel('y')
plt.legend()
plt.grid(True)
plt.show()
