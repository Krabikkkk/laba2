"""Программа для проверки и поиска валилеых e-mail адресов.

Реализует:
- проверку одной строки на корректность e-mail;
- поиск e-mail адресов в тексте;
- поиск в файле;
- поиск по URL.
"""

import re
import requests

# регулярное выражение для проверки валидности email
EMAIL_REGEX = re.compile(
    r'^(?:[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*)@'
    r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'
    r'[A-Za-z]{2,63}$'
)

# тоже самое но без якорей для проверки/поиска по всему тексту
FIND_EMAILS_REGEX = re.compile(
    r'(?:[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*)@'
    r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'
    r'[A-Za-z]{2,63}'
)


def is_valid_email(email: str) -> bool:
    return EMAIL_REGEX.match(email) is not None


def find_emails_in_text(text: str) -> list[str]:
    return FIND_EMAILS_REGEX.findall(text)


def find_emails_in_file(path: str) -> list[str]:
    with open(path, encoding='utf-8') as file:
        content = file.read()
    return find_emails_in_text(content)


def find_emails_on_url(url: str) -> list[str]:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    return find_emails_in_text(response.text)


def main() -> None:
    print("1 - проверить один e-mail")
    print("2 - найти e-mail в файле")
    print("3 - найти e-mail на веб-странице по URL")
    choice = input("Выберите режим: ")

    if choice == "1":
        email = input("Введите e-mail: ")
        if is_valid_email(email):
            print("E-mail корректен")
        else:
            print("E-mail некорректен")

    elif choice == "2":
        path = input("Введите путь к файлу: ")
        try:
            emails = find_emails_in_file(path)
        except FileNotFoundError:
            print("Файл не найден, проверьте путь.")
        else:
            if emails:
                print("Найденные e-mail:", emails)
            else:
                print("В файле e-mail адреса не найдены.")


    elif choice == "3":
        url = input("Введите URL: ")
        try:
            emails = find_emails_on_url(url)
        except requests.RequestException as error:
            print("Ошибка при обращении к URL:", error)
        else:
            if emails:
                print("Найденные e-mail:", emails)
            else:
                print("На странице e-mail адреса не найдены.")

    else:
        print("Неизвестный режим")


if __name__ == "__main__":
    main()
