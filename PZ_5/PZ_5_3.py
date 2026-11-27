# Даны три целых числа. Определить у какого числа больше сумма цифр. 
# Вывод результата предусмотреть в основной программе. Расчет суммы цифр оформить в функции.

def summa(n):
    s = 0
    while n > 0:
        s += n % 10
        n = n // 10
    return s

a = int(input('Введите первое число: '))
b = int(input('Введите второе число: '))
c = int(input('Введите третье число: '))

summa_a = summa(a)
summa_b = summa(b)
summa_c = summa(c)

print(f'Сумма цифр первого числа ({a}): {summa_a}\nСумма цифр второго числа ({b}): {summa_b}\nСумма цифр третьего числа ({c}): {summa_c}')

if summa_a > summa_b and summa_a > summa_c:
    print(f'Наибольшая сумма цифр у числа {a}')
elif summa_b > summa_a and summa_b > summa_c:
    print(f'Наибольшая сумма цифр у числа {b}')
elif summa_c > summa_a and summa_c > summa_b:
    print(f'Наибольшая сумма цифр у числа {c}')
else:
    print('Наибольшая сумма цифр одинакова у нескольких чисел')