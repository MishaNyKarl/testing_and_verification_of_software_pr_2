def is_prime(n: int) -> bool:
    """Проверка, является ли число простым"""
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True


def fibonacci_numbers(limit: int) -> list[int]:
    """Генерация чисел Фибоначчи до limit (включительно)"""
    if limit <= 0:
        return []
    if limit == 1:
        return [0, 1]
    fibs = [0, 1]
    while fibs[-1] + fibs[-2] <= limit:
        fibs.append(fibs[-1] + fibs[-2])
    return fibs


def filter_even(numbers: list[int]) -> list[int]:
    """Фильтрация чётных чисел из списка"""
    return [n for n in numbers if n % 2 == 0]


def filter_odd(numbers: list[int]) -> list[int]:
    """Фильтрация нечётных чисел из списка"""
    return [n for n in numbers if n % 2 != 0]


def primes_in_range(start: int, end: int) -> list[int]:
    """Возвращает список простых чисел в диапазоне [start, end]"""
    return [n for n in range(start, end + 1) if is_prime(n)]
