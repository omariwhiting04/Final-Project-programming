import re

TOKEN_TYPES = [
    ("SIZE",     r"\d+(GB|MB|TB)"),
    ("DURATION", r"\d+d"),
    ("CIDR",     r"\d+\.\d+\.\d+\.\d+/\d+"),
    ("NUMBER",   r"\d+"),
    ("IDENT",    r"[A-Za-z_][A-Za-z0-9_\-]*"),
    ("EQUALS",   r"="),
    ("WHITESPACE", r"[ \t\n]+"),
]

class Token:
    def __init__(self, type, value):
        self.type = type
        self.value = value
    def __repr__(self):
        return f"Token({self.type}, {self.value})"

def tokenize(text):
    tokens = []
    i = 0

    while i < len(text):
        matched = False

        for tok_type, pattern in TOKEN_TYPES:
            regex = re.compile(pattern)
            match = regex.match(text, i)
            if match:
                value = match.group(0)
                if tok_type != "WHITESPACE":
                    tokens.append(Token(tok_type, value))
                i = match.end(0)
                matched = True
                break

        if not matched:
            raise Exception(f"Unexpected character '{text[i]}' at position {i}")

    return tokens
