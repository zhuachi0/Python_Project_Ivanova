# Рассчитать и вывести периметр и площадь прямоугольника. 
# Расчеты оформить в функции.

def rasschet(a, b):
    perim = (a + b) * 2
    ploshad = a * b
    print(f'Периметр: {perim}')
    print(f'Площадь: {ploshad}')

shirina = float(input('Введите ширину: '))
dlina = float(input('Введите длину: '))

rasschet(shirina, dlina)



