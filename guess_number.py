"""Угадай число — простой проект для новичка.

Функции:
- new_secret(max_n, seed=None) -> int
- get_hint(secret, guess) -> 'higher'|'lower'|'correct'
- play(max_n=100) -> интерактивная игра

Запуск:
    python guess_number.py
"""

import random


def new_secret(max_n=100, seed=None):
    """Вернуть случайное число от 1 до max_n.
    Для тестов можно передать seed.
    """
    if seed is not None:
        rnd = random.Random(seed)
        return rnd.randint(1, max_n)
    return random.randint(1, max_n)


def get_hint(secret, guess):
    """Вернуть подсказку: 'higher' (нужно больше), 'lower' (нужно меньше), 'correct'."""
    try:
        g = int(guess)
    except (TypeError, ValueError):
        return "invalid"
    if g < secret:
        return 'higher'
    if g > secret:
        return 'lower'
    return 'correct'


def play(max_n=100):
    secret = new_secret(max_n)
    attempts = 0
    print(f"Я загадал число от 1 до {max_n}. Попробуй угадать!")
    while True:
        attempts += 1
        guess = input('Твой вариант: ')
        hint = get_hint(secret, guess)
        if hint == 'invalid':
            print('Пожалуйста, вводи целые числа.')
            continue
        if hint == 'correct':
            print(f'Верно! Это {secret}. Попыток: {attempts}')
            return attempts
        if hint == 'higher':
            print('Загаданное число БОЛЬШЕ.')
        elif hint == 'lower':
            print('Загаданное число МЕНЬШЕ.')


# небольшие тесты/демонстрация, выполняются при неинтерактивном запуске
def _run_self_tests():
    print('Запускаю быстрые самопроверки...')
    s = new_secret(100, seed=42)
    assert 1 <= s <= 100
    assert get_hint(s, s) == 'correct'
    assert get_hint(s, s - 1) == 'higher'
    assert get_hint(s, s + 1) == 'lower'
    assert get_hint(s, 'abc') == 'invalid'
    print('Самопроверки успешны.')


if __name__ == '__main__':
    # Если запускают из терминала, выполняем игру; если нужно тестирование - раскомментируйте
    # _run_self_tests()
    play()