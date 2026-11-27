# Дано число R и список размера N. Найти два соседних элемента списка, 
# сумма которых наиболее близка к числу R, и вывести эти элементы в порядке 
# возрастания их индексов (определение наиболее близких чисел - то есть такой 
# элемент AK, для которого величина |AK - R| является минимальной).

import random


r = int(input('Введите число: '))

n = int(input('Введите размер списка: '))

lst = []

for i in range(n):
    lst.append(random.randint(0, 100))

print(f'Список: {lst}')

sum_par = 0
razn = 0
min_razn = abs((lst[0] + lst[1] - r))
otv1 = lst[0]
otv2 = lst[1]

for i in range(0, n-1):
    sum_par = lst[i] + lst[i + 1]
    razn = abs(sum_par - r)
    if razn < min_razn:
        min_razn = razn
        otv1 = lst[i]
        otv2 = lst[i + 1]

print(f'Элементы списка, сумма которых более близка к числу {r}: {otv1}, {otv2}')