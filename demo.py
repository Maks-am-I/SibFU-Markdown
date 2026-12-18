from markup import bold, itallic

cases = [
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

for function, source, expected in cases:
    result = function(source)
    print(f'{function.__name__}({source!r}) -> {result!r}')
    if result != expected:
        raise AssertionError(f'Ожидалось {expected!r}')

print(f'Пройдено проверок: {len(cases)}')
