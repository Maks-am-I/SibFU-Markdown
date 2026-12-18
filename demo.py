from markup import bold, itallic

CASES = [
    (bold, '**bold text**', '<strong>bold text</strong>'),
    (itallic, '*курсив*', '<em>курсив</em>'),
    (bold, '**СФУ**', '<strong>СФУ</strong>'),
    (itallic, '*два слова*', '<em>два слова</em>'),
    (bold, 'текст', 'текст'),
    (itallic, 'текст', 'текст'),
    (bold, '**нет конца', '**нет конца'),
    (itallic, 'конец*', 'конец*'),
    (bold, '*abc*', '*abc*'),
    (itallic, '**abc**', '**abc**'),
    (bold, '', ''),
    (itallic, '', ''),
    (bold, '****', '****'),
    (itallic, '**', '**'),
    (bold, '***abc***', '***abc***'),
    (itallic, '*a*b*', '<em>a*b</em>'),
]


def main():
    passed = 0
    for function, text, expected in CASES:
        result = function(text)
        print(function.__name__, repr(text), '->', repr(result))
        if result == expected:
            passed += 1
        else:
            print('Ошибка. Ожидалось:', repr(expected))

    print('Успешных проверок:', passed, 'из', len(CASES))


if __name__ == '__main__':
    main()
