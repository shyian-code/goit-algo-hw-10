import numpy as np
import scipy.integrate as spi
import matplotlib.pyplot as plt

# Визначення функції та меж інтегрування
def f(x):
    return x ** 2

a = 0  # Нижня межа
b = 2  # Верхня межа

def monte_carlo_integration(func, a, b, num_points=100000):
    """
    Обчислення інтеграла методом Монте-Карло.
    Генеруються випадкові точки в прямокутнику, і рахується відношення тих, що під кривою.
    """
    # Максимальне значення функції на відрізку [0, 2] (для f(x)=x^2 це 4)
    max_y = func(b) 
    
    # Генерація випадкових точок x та y
    x_random = np.random.uniform(a, b, num_points)
    y_random = np.random.uniform(0, max_y, num_points)
    
    # Кількість точок, що потрапили під криву (y <= f(x))
    under_curve = np.sum(y_random <= func(x_random))
    
    # Площа прямокутника = ширина * висота
    rect_area = (b - a) * max_y
    
    # Площа під кривою (інтеграл)
    integral_area = rect_area * (under_curve / num_points)
    return integral_area

if __name__ == "__main__":
    # Аналітичне обчислення за допомогою SciPy quad
    quad_result, quad_error = spi.quad(f, a, b)
    
    # Обчислення методом Монте-Карло (100_000 точок)
    mc_result = monte_carlo_integration(f, a, b, num_points=100000)
    
    print(f"Аналітичний інтеграл (quad): {quad_result:.5f}")
    print(f"Інтеграл методом Монте-Карло: {mc_result:.5f}")
    print(f"Абсолютна похибка: {abs(quad_result - mc_result):.5f}")

    # Побудова графіка (як вимагалося у завданні)
    x = np.linspace(-0.5, 2.5, 400)
    y = f(x)

    fig, ax = plt.subplots()
    ax.plot(x, y, 'r', linewidth=2)

    ix = np.linspace(a, b)
    iy = f(ix)
    ax.fill_between(ix, iy, color='gray', alpha=0.3)

    ax.set_xlim([x[0], x[-1]])
    ax.set_ylim([0, max(y) + 0.1])
    ax.set_xlabel('x')
    ax.set_ylabel('f(x)')

    ax.axvline(x=a, color='gray', linestyle='--')
    ax.axvline(x=b, color='gray', linestyle='--')
    ax.set_title(f'Графік інтегрування f(x) = x^2 від {a} до {b}')
    plt.grid()
    plt.show()