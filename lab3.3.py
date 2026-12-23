import numpy as np

l12 = 9
l21 = 11
l23 = 15
l31 = 14  # Исправлено: было 1

# Матрица коэффициентов системы уравнений
A = np.array([
    [1, 1, 1],                   # Нормировочное условие
    [-l12, l21, l31],            # Из уравнения для P1'(t) = 0
    [l12, -(l21 + l23), 0]       # Из уравнения для P2'(t) = 0
])

# Вектор правой части
B = np.array([1, 0, 0])

# Решение системы
P_stationary = np.linalg.solve(A, B)

# Вывод результатов
print("Предельные вероятности:")
print(f"P1 = {P_stationary[0]:.4f}")
print(f"P2 = {P_stationary[1]:.4f}")
print(f"P3 = {P_stationary[2]:.4f}")
print(f"Проверка суммы (должна быть 1): {sum(P_stationary):.4f}")
