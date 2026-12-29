import math

n = int(input("Введите количество сторон многоугольника n: "))
sum_angles = (n - 2) * 180
alpha = sum_angles / n
print(f"Сумма внутренних углов: {sum_angles} градусов")
print(f"Внутренний угол alpha: {alpha:.2f} градусов")

print("\n--- Задача 2 ---")
s = float(input("Введите массу груза s (в тоннах): "))
b = float(input("Введите грузоподъемность автомобиля b (в тоннах): "))

count_cars = math.ceil(s / b)

print(f"Количество автомобилей: {count_cars}")