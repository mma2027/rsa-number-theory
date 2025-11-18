# common.py

# ANSI colors
RESET = "\033[0m"
BOLD  = "\033[1m"
CYAN  = "\033[36m"
GREEN = "\033[32m"
YELLOW = "\033[33m"
MAGENTA = "\033[35m"
SOFT = "\033[37m"

# Named ASCII codes (control chars + space + DEL)
ASCII_NAMES = {
    "NUL": 0, "SOH": 1, "STX": 2, "ETX": 3, "EOT": 4, "ENQ": 5, "ACK": 6,
    "BEL": 7, "BS": 8, "TAB": 9, "LF": 10, "VT": 11, "FF": 12, "CR": 13,
    "SO": 14, "SI": 15, "DLE": 16, "DC1": 17, "DC2": 18, "DC3": 19, "DC4": 20,
    "NAK": 21, "SYN": 22, "ETB": 23, "CAN": 24, "EM": 25, "SUB": 26, "ESC": 27,
    "FS": 28, "GS": 29, "RS": 30, "US": 31,
    "SPACE": 32,
    "DEL": 127,
}

CODE_TO_NAME = {v: k for k, v in ASCII_NAMES.items()}


def ascii_to_code(token: str) -> int:
    """
    Convert a token to an integer code:
      - Named control (e.g. 'ESC', 'DC1', 'SPACE')
      - A decimal number string (e.g. '200')
      - A single ASCII character (e.g. '@', 'A', '#')
    """
    t = token.upper()

    # Named control / special
    if t in ASCII_NAMES:
        return ASCII_NAMES[t]

    # Decimal number (for arbitrary ciphertext)
    if token.isdigit():
        return int(token)

    # Single ASCII character
    if len(token) == 1:
        try:
            token.encode("ascii")
        except UnicodeEncodeError:
            raise ValueError(f"Non-ASCII character: {token!r}")
        return ord(token)

    raise ValueError(f"Invalid ASCII token: {token!r}")


def code_to_token(code: int) -> str:
    """
    Convert an integer code to a display token:
      - Use a control-name like 'ESC' or 'DC1' if available
      - Use the character itself if it's printable ASCII
      - Otherwise use the decimal string (e.g. '200')
    """
    if code in CODE_TO_NAME:
        return CODE_TO_NAME[code]

    # Printable ASCII (basic)
    if 32 <= code <= 126:
        return chr(code)

    # Fallback to decimal
    return str(code)


def mod_inverse(E: int, phi: int) -> int:
    """Compute D such that E*D ≡ 1 (mod phi)."""
    def egcd(a, b):
        if b == 0:
            return (a, 1, 0)
        g, x1, y1 = egcd(b, a % b)
        return (g, y1, x1 - (a // b) * y1)

    g, x, _ = egcd(E, phi)
    if g != 1:
        raise ValueError("E and phi are not coprime — no modular inverse.")
    return x % phi


def decrypt_value(c: int, D: int, mod: int) -> int:
    """RSA decryption primitive."""
    return pow(c, D, mod)


def encrypt_value(w: int, E: int, mod: int) -> int:
    """RSA encryption primitive."""
    return pow(w, E, mod)
