# Описать функцию ShiftRight3(A, B, C), выполняющую правый циклический сдвиг: 
# значение A переходит в B, значение B — в C, значение C — в A 
# (A, B, C — вещественные параметры, являющиеся одновременно входными и выходными). 
# С помощью этой функции выполнить правый циклический сдвиг для двух данных наборов 
# из трех чисел: (A1, B1, C1) и (A2, B2, C2).

def ShiftRight3(A, B, C):
    A, B, C = C, A, B
    return A, B, C

a1 = input('Введите первое число первого набора: ')

while type(a1) != float:
    try:
        a1 = float(a1)
    except ValueError:
        print('Нужно ввести число')
        a1 = input('Введите первое число первого набора: ')

b1 = input('Введите второе число первого набора: ')

while type(b1) != float:
    try:
        b1 = float(b1)
    except ValueError:
        print('Нужно ввести число')
        b1 = input('Введите второе число первого набора: ')

c1 = input('Введите третье число первого набора: ')

while type(c1) != float:
    try:
        c1 = float(c1)
    except ValueError:
        print('Нужно ввести число')
        c1 = input('Введите третье число первого набора: ')

res1 = ShiftRight3(a1, b1, c1)
print(f'Результат сдвига: {res1}')

a2 = input('Введите первое число второго набора: ')

while type(a2) != float:
    try:
        a2 = float(a2)
    except ValueError:
        print('Нужно ввести число')
        a2 = input('Введите первое число второго набора: ')

b2 = input('Введите второе число второго набора: ')

while type(b2) != float:
    try:
        b2 = float(b2)
    except ValueError:
        print('Нужно ввести число')
        b2 = input('Введите второе число второго набора: ')

c2 = input('Введите третье число второго набора: ')

while type(c2) != float:
    try:
        c2 = float(c2)
    except ValueError:
        print('Нужно ввести число')
        c2 = input('Введите третье число второго набора: ')

res2 = ShiftRight3(a2, b2, c2)

print(f'Результат сдвига: {res2}')