# Дан список A размера N. Вывести вначале его элементы с 
# четными номерами (в порядке возрастания номеров), а затем — элементы с нечетными номерами 
# (также в порядке возрастания номеров): A2, A4, A6, ..., A1, A3, A5, ...  
# Условный оператор не использовать.

import random


n = int(input('Введите размер списка: '))

a = []
chet = []
nechet = []

for i in range(n):
    a.append(random.randint(0, 100))
print(a)

for i in range(1, n, 2):
    chet.append(a[i])

for i in range(0, n, 2):
    nechet.append(a[i])

a = chet + nechet
print(a)
