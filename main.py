# номер 1
print('привет, друг')
# номер 2
name = input('Как тебя зовут?')
print('Привет', name, '!')
# номер 3 и задаю числа для него
n1 = int(input('введи первое число'))
n2 = int(input('введи второе число'))
print(n1 + n2)
# номер 4 и задаю числа для номеров 4-9 включительно
sn1 = int(input('введи первое число'))
sn2 = int(input('введи второе число'))
pr = sn1 * sn2
dl = sn1 / sn2
dlc = sn1 // sn2
dlost = sn1 % sn2
razn = sn1 - sn2
sm = sn1 + sn2
st = sn1
sn2
# порядок выведение мат операцтий из номера 4(произведение, деления,сумма,вычитание,степень)
print(pr, dl, dlost, dlc, sm, razn, st)
# номер 5 со старыми числами
if sn1 % 2 == 0:
    print('первое число четное')
else:
    print('первое число нечетное')
if sn2 % 2 == 0:
    print('второе число четное')
else:
    print('второе число нечетное')
# номер 6 со старыми числами
if sn1 > 0:
    print(str(sn1), '>0')
elif sn1 < 0:
    print(str(sn1), '<0')
else:
    print(str(sn1), '=0')
# номер 7 со старыми числами
umn_table1 = []
for i in range(1, 11):
    umn_table1.append(i * sn1)
umn_table2 = []
for i in range(1, 11):
    umn_table2.append(i * sn2)
print(umn_table1)
print(umn_table2)


# номер 8 со старыми числами
def factorial(x):
    ans = 1

    if x < 0:
        raise ValueError('x должен быть больше 0')

    for i in range(1, x + 1):
        ans *= i

    return ans


f1 = factorial(sn1)
f2 = factorial(sn2)
print(f1, f2)


# номер 9 со старыми числами
def m(n):
    a = []
    for i in range(1, int(n**0.5) + 1):
        if n % i == 0:
            a.append(i)
            a.append(n // i)
    return a


if len(m(sn1)) == 2:
    print('первое число простое')
if len(m(sn2)) == 2:
    print('второе число простое')
# номер 10 с новыми числами
n_1 = int(input('введи первое число'))
n_2 = int(input('введи второе число'))
n_3 = int(input('введи третье число'))
if n_1 > n_2 and n_1 > n_3: print(n_1, 'наибольшее')
if n_1 > n_2 and n_1 < n_3: print(n_3, 'наибольшее')
if n_1 < n_2 and n_1 > n_3: print(n_2, 'наибольшее')
factorial(5)