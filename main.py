from markup import bold, itallic


def main():
    while True:
        print('1. Полужирный текст (**текст**)')
        print('2. Курсив (*текст*)')
        print('0. Выход')
        choice = input('Выберите пункт: ').strip()

        if choice == '0':
            break
        if choice not in ('1', '2'):
            print('Ошибка: выберите 0, 1 или 2.')
            continue

        text = input('Введите строку: ')
        if choice == '1':
            result = bold(text)
        else:
            result = itallic(text)

        print('Результат:', result)


if __name__ == '__main__':
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print('\nВвод завершён.')
