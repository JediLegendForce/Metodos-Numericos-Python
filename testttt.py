import numpy as np

tiempo = [0, 10, 20, 30, 40, 50]
temperatura = [25, 30, 35, 40, 38, 33]

coeficientes = np.polyfit(tiempo, temperatura, 5)
polinomio = np.poly1d(coeficientes)

print("Polinomio de ajuste:")
print(polinomio)
