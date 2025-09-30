import pytest
from dasha.number_filter_module import (
    is_prime,
    fibonacci_numbers,
    filter_even,
    filter_odd,
    primes_in_range
)


# --- Тесты для is_prime ---
def test_is_prime_small_numbers():
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(4) is False
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-5) is False


def test_is_prime_large_prime():
    assert is_prime(97) is True


# --- Тесты для fibonacci_numbers ---
def test_fibonacci_basic():
    assert fibonacci_numbers(0) == []
    assert fibonacci_numbers(1) == [0, 1]
    assert fibonacci_numbers(10) == [0, 1, 1, 2, 3, 5, 8]


def test_fibonacci_negative():
    assert fibonacci_numbers(-5) == []


def test_fibonacci_includes_limit_if_fib():
    fibs = fibonacci_numbers(8)
    assert fibs[-1] == 8

# --- Тесты для filter_even ---
def test_filter_even_mixed():
    numbers = [1, 2, 3, 4, 5, 6]
    assert filter_even(numbers) == [2, 4, 6]


def test_filter_even_all_odd():
    assert filter_even([1, 3, 5]) == []


# --- Тесты для filter_odd ---
def test_filter_odd_mixed():
    numbers = [1, 2, 3, 4, 5, 6]
    assert filter_odd(numbers) == [1, 3, 5]


def test_filter_odd_all_even():
    assert filter_odd([2, 4, 6]) == []


# --- Тесты для primes_in_range ---
def test_primes_in_range_basic():
    assert primes_in_range(1, 10) == [2, 3, 5, 7]


def test_primes_in_range_with_negative():
    assert primes_in_range(-5, 5) == [2, 3, 5]


def test_primes_in_range_empty():
    assert primes_in_range(14, 16) == []
