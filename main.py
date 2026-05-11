from lab_functions import read_data, save_data, process_number, get_result_message

FILENAME = 'MyData.txt'

LANG_NAMES = {
    'uk': 'Українська',
    'en': 'English',
}


def main():
    n = None
    lang = None

    try:
        n, lang = read_data(FILENAME)
    except (FileNotFoundError, ValueError, IndexError, OSError):
        n = int(input("Введіть ціле число n: "))
        lang = input("Введіть мову інтерфейсу: ")
        save_data(FILENAME, n, lang)
        print(f"Дані збережено в файл [{FILENAME}]")
        return

    print(f"Мова: {LANG_NAMES.get(lang, lang)}")
    print(f"Ціле число n: {n}")

    abs_n = abs(n)
    half = process_number(n)

    print(get_result_message(abs_n, half, lang))


if __name__ == '__main__':
    main()
