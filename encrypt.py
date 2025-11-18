# encrypt.py

import math

# ---------- COLORS ----------
RED    = "\033[91m"
GREEN  = "\033[92m"
CYAN   = "\033[96m"
YELLOW = "\033[93m"
RESET  = "\033[0m"
BOLD   = "\033[1m"

# ---------- ASCII NAME MAPS ----------
ASCII_NAMES = {
    "NUL":0,"SOH":1,"STX":2,"ETX":3,"EOT":4,"ENQ":5,"ACK":6,"BEL":7,
    "BS":8,"TAB":9,"LF":10,"VT":11,"FF":12,"CR":13,"SO":14,"SI":15,
    "DLE":16,"DC1":17,"DC2":18,"DC3":19,"DC4":20,"NAK":21,"SYN":22,
    "ETB":23,"CAN":24,"EM":25,"SUB":26,"ESC":27,"FS":28,"GS":29,"RS":30,"US":31,
    "SPACE":32,"DEL":127
}
ASCII_REVERSE = {v: k for k, v in ASCII_NAMES.items()}


# ---------- RSA ENCRYPT ----------
def encrypt_value(W, E, n):
    return pow(W, E, n)


# ---------- MAIN ----------
def main():
    print(f"{CYAN}{BOLD}=== RSA Encryption ==={RESET}\n")

    # ---------- INPUT ----------
    p = int(input(f"{YELLOW}Enter prime p: {RESET}"))
    q = int(input(f"{YELLOW}Enter prime q: {RESET}"))

    n = p * q
    phi = (p - 1) * (q - 1)

    print(f"{CYAN}n = {n}{RESET}")
    print(f"{CYAN}phi(n) = {phi}{RESET}")

    E = int(input(f"{YELLOW}Choose encryption exponent E (coprime to phi): {RESET}"))

    message = input(f"\n{GREEN}Enter message to encrypt:{RESET} ")

    # ---------- ASCII conversion ----------
    ascii_values = [ord(c) for c in message]

    print(f"\n{CYAN}ASCII values:{RESET} {ascii_values}")

    # ---------- Encryption ----------
    encrypted = [encrypt_value(W, E, n) for W in ascii_values]

    # ---------- Pretty output ----------
    print(f"\n{GREEN}{BOLD}Encrypted output tokens:{RESET}")

    pretty_tokens = []
    for num in encrypted:
        if num in ASCII_REVERSE:
            pretty_tokens.append(ASCII_REVERSE[num])
        else:
            pretty_tokens.append(chr(num))

    print(" ".join(pretty_tokens))


if __name__ == "__main__":
    main()
