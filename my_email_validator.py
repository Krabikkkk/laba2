import re
import requests


EMAIL_REGEX = re.compile(
    r'^(?:[A-Za-z0-9_%+-]+(?:\.[A-Za-z0-9_%+-]+)*)@'
    r'(?:[A-Za-z0-9](?:[A-Za-z0-9-]*[A-Za-z0-9])?\.)+'
    r'[A-Za-z]{2,63}$'
)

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
        emails = find_emails_in_file(path)
        print("Найденные e-mail:", emails)

    elif choice == "3":
        url = input("Введите URL: ")
        emails = find_emails_on_url(url)
        print("Найденные e-mail:", emails)

    else:
        print("Неизвестный режим")


if __name__ == "__main__":
    main()
