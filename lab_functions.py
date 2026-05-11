def is_even(n: int) -> bool:
    return n % 2 == 0


def ends_with_digit_3(n: int) -> bool:
    return abs(n) % 10 == 3


def read_data(filename: str) -> tuple:
    with open(filename, 'r', encoding='utf-8') as f:
        lines = f.readlines()
    if len(lines) < 2:
        raise ValueError("Недостатньо даних у файлі")
    n = int(lines[0].strip())
    lang = lines[1].strip()
    if lang not in ('uk', 'en'):
        raise ValueError("Недійсний код мови")
    return n, lang


def save_data(filename: str, n: int, lang: str) -> None:
    with open(filename, 'w', encoding='utf-8') as f:
        f.write(f"{n}\n{lang}\n")


def process_number(n: int) -> int:
    if n < 0:
        n = -n
    return n // 2


def get_result_message(abs_n: int, half: int, lang: str) -> str:
    even = is_even(half)
    ends3 = ends_with_digit_3(half)

    if lang == 'uk':
        msg = f"{abs_n}/2={half}\n"
        if even and ends3:
            msg += f"Число {half} є парним, закінчується цифрою 3."
        elif even:
            msg += f"Число {half} є парним, не закінчується цифрою 3."
        elif ends3:
            msg += f"Число {half} не є парним, закінчується цифрою 3."
        else:
            msg += f"Число {half} не є парним, не закінчується цифрою 3."
    else:
        msg = f"{abs_n}/2={half}\n"
        if even and ends3:
            msg += f"Number {half} is even, ends with digit 3."
        elif even:
            msg += f"Number {half} is even, does not end with digit 3."
        elif ends3:
            msg += f"Number {half} is not even, ends with digit 3."
        else:
            msg += f"Number {half} is not even, does not end with digit 3."

    return msg
