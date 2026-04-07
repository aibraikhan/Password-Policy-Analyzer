import re

def main():

    while True:
        password = input("Напишите ваш пароль: ")
        if len(password) < 8:
            print("Ваш пароль слабый!")
            continue
        else:
            has_digit = re.search(r"\d", password)
            has_lower = re.search(r"[a-z]", password)
            has_upper = re.search(r"[A-Z]", password)
            has_special = re.search(r"[@_!#$%^&*()<>?/\|}{~:]", password)
            if has_upper and has_lower and has_digit and has_special:
                print("У вас достаточно хороший пароль!")
            if not has_digit:
                print("Нужно добавить цифр в ваш пароль!")
            if not has_lower:
                print("Нужно добавить буквы в ваш пароль!")
            if not has_upper:
                print("Нужно добавить заглавные буквы в ваш пароль!")
            if not has_special:
                print("Нужно добавить спец. символ в ваш пароль!")

        input("Нажмите ENTER чтобы чтобы проверить другой пароль...")


if __name__ == "__main__":
    main()
