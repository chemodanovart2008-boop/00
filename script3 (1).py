
import math
# Задача 1. Функция square()


def square_return(n):
    """Возвращает квадрат числа."""
    return n ** 2


def square_print(n):
    """Выводит сообщение на экран и ничего не возвращает."""
    print(f"Квадрат числа равен: {n ** 2}")


def square_print_return(n):
    """Выводит сообщение на экран и возвращает квадрат числа."""
    result = n ** 2
    print(f"Квадрат числа равен: {result}")
    return result

# Задача 2. Функция nums()

def nums(n):
    """Возвращает список: [число до, число после]."""
    return [n - 1, n + 1]



# Задача 3. Функция str_lower()

def str_lower(s):
    """Возвращает список слов строки в нижнем регистре."""
    return [word.lower() for word in s.split()]
# Задача 4. Функция my_log()


def my_log(lst):
    """Возвращает список натуральных логарифмов.
    Для чисел <= 0 на соответствующем месте стоит None."""
    return [math.log(x) if x > 0 else None for x in lst]

# Задача 5.

def make_dict(names, ages):
    """Если длины списков равны — возвращает словарь имя-возраст,
    иначе выводит сообщение и возвращает пустой словарь."""
    if len(names) == len(ages):
        return dict(zip(names, ages))
    else:
        print("Списки имеют разную длину")
        return {}


# Задача 6. Функция binom_prob() + f(x)

def binom_prob(p, n, k):
    """Вероятность ровно k успехов в n испытаниях Бернулли
    с вероятностью успеха p (формула Бернулли)."""
    C = math.comb(n, k)  # число сочетаний C_n^k
    return C * (p ** k) * ((1 - p) ** (n - k))


def f(x):
    """f(x) = 1 / (x^2 + 1)."""
    return 1 / (x ** 2 + 1)

# Задача 7. Функция all_sort()

def all_sort(*args):
    """Принимает произвольное число аргументов и
    возвращает отсортированный по возрастанию список."""
    return sorted(args)




def main():
    print("ЗАДАЧА 1. Функция square()")
    print("square_return(5)          ->", square_return(5))
    print("square_print(5):")
    square_print(5)
    print("square_print_return(5)    ->", square_print_return(5))


    print("ЗАДАЧА 2. Функция nums()")
    print("nums(7)                   ->", nums(7))


    print("ЗАДАЧА 3. Функция str_lower()")

    text = "В лесу родилась ёлочка В лесу она росла"
    print("Вход:", text)
    print("Выход:", str_lower(text))

    print("ЗАДАЧА 4. Функция my_log()")

    lst = [1, 3, 2.5, -1, 9, 0, 2.71]
    print("Вход:", lst)
    print("Выход:", my_log(lst))

    print("ЗАДАЧА 5. Списки имён и возрастов")
    print("Пример 1 (равные длины):",
          make_dict(["Ann", "Tim", "Sam"], [12, 23, 17]))
    print("Пример 2 (разные длины):",
          make_dict(["Ann", "Tim", "Sam"], [12, 23, 17, 45]))

    print("ЗАДАЧА 6. Функция binom_prob()")
    print("f(1) = 1 / (1^2 + 1)     ->", f(1))
    # Урна: 6 белых, 4 чёрных, 7 извлечений с возвращением, ровно 5 белых
    p, n, k = 6 / 10, 7, 5
    print(f"P_7(5), p=0.6            -> {binom_prob(p, n, k)}")


    print("ЗАДАЧА 7. Функция all_sort()")
    print("all_sort(7, 6, 1, 3, 8, 0, -2) ->",
          all_sort(7, 6, 1, 3, 8, 0, -2))


if __name__ == "__main__":
    main()