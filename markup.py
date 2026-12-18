def bold(s: str) -> str:
    marker = '**'
    if not s.startswith(marker) or not s.endswith(marker):
        return s

    text = s[2:-2]
    if not text or text.startswith('*') or text.endswith('*'):
        return s

    return '<strong>' + text + '</strong>'


def itallic(s: str) -> str:
    marker = '*'
    if not s.startswith(marker) or not s.endswith(marker):
        return s

    text = s[1:-1]
    if not text or text.startswith('*') or text.endswith('*'):
        return s

    return '<em>' + text + '</em>'
