from math import factorial
#Первая часть
s = input("Введите слово (ё считается как е): ").lower()
s = s.replace("ё", "е") #Так как в python буква ё стоит после всего алфавита

if s == "":
    print("Ошибка: вы ничего не ввели")
elif not s.isalpha():
    print("Ошибка: в слове должны быть только буквы, без пробелов, цифр и знаков")
elif len(set(s)) != len(s):
    print("Ошибка: буквы не должны повторяться")
else:
    alf = sorted(s)
    num = 1
    for i in range(len(s)-1):
        k = alf.index(s[i])
        num += k * factorial(len(s)-i-1) #Количество перестановок букв, находящихся до текущей буквы
        alf.remove(s[i])
    print(num)

#Вторая часть
letters = input("Введите буквы (ё считается как е): ").lower().replace("ё", "е")

if letters == "":
    print("Ошибка: вы не ввели буквы")
elif letters.isdecimal():
    print("Ошибка: нужны буквы, а введено число:", letters)
elif not letters.isalpha():
    print("Ошибка: нужны только буквы, а введено:", letters)
elif len(set(letters)) != len(letters):
    print("Ошибка: буквы не должны повторяться:", letters)
else:
    number = input("Введите номер: ")
    total = factorial(len(letters)) #Сколько всего перестановок

    if not number.isdecimal():
        print("Ошибка: нужно целое положительное число, а введено:", number)
    elif int(number) < 1 or int(number) > total:
        print("Ошибка: номер должен быть от 1 до", total)
    else:
        alf = sorted(letters)
        n = int(number) - 1
        word = ""
        while alf:
            f = factorial(len(alf) - 1) #Сколько слов начинается с каждой буквы
            k = n//f
            word += alf[k]
            alf.remove(alf[k])
            n = n % f

        print(word)