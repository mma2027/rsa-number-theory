# decrypt.py

from common import (
    RESET, BOLD, CYAN, GREEN, YELLOW, MAGENTA, SOFT,
    ascii_to_code, code_to_token,
    decrypt_value, mod_inverse,
)

# If you already have your own findPrimes, you can keep that.
# Here's a simple placeholder:
def findPrimes(n: int):
    """Toy factorization for small n = p*q."""
    for p in range(2, n):
        if n % p == 0:
            q = n // p
            return p, q
    raise ValueError("Could not factor n into p*q (for small toy RSA only).")


def main():
    print(f"{BOLD}{CYAN}=== RSA Decryption ==={RESET}\n")

    print(f"{SOFT}Enter ASCII ciphertext tokens separated by spaces.{RESET}")
    print(f"{SOFT}Examples:{RESET} {YELLOW}@ # $%{RESET}, {YELLOW}A B C{RESET}, {YELLOW}ESC DC1 200{RESET}")
    tokens = input(f"{MAGENTA}> {RESET}").strip().split()

    # Convert tokens → numeric ciphertext values
    C_list = [ascii_to_code(tok) for tok in tokens]

    print(f"\n{BOLD}Ciphertext codes:{RESET} {CYAN}{C_list}{RESET}")
    print(f"{BOLD}Ciphertext tokens (normalized):{RESET} "
          f"{YELLOW}{' '.join(code_to_token(c) for c in C_list)}{RESET}")

    mod = int(input(f"\n{SOFT}Enter n = p*q (modulus): {RESET}"))
    E = int(input(f"{SOFT}Enter public exponent E: {RESET}"))

    p, q = findPrimes(mod)
    print(f"\n{BOLD}Factored n:{RESET} p = {GREEN}{p}{RESET}, q = {GREEN}{q}{RESET}")

    phi = (p - 1) * (q - 1)
    D = mod_inverse(E, phi)
    print(f"{BOLD}phi(n):{RESET} {phi}")
    print(f"{BOLD}Private exponent D:{RESET} {GREEN}{D}{RESET}")

    # Decrypt each number
    ascii_array = [decrypt_value(C, D, mod) for C in C_list]

    print(f"\n{BOLD}Decrypted ASCII codes:{RESET} {CYAN}{ascii_array}{RESET}")
    print(f"{BOLD}Decrypted ASCII tokens:{RESET} "
          f"{YELLOW}{' '.join(code_to_token(v) for v in ascii_array)}{RESET}")

    plaintext = "".join(chr(v) for v in ascii_array)

    print(f"\n{BOLD}{GREEN}Decrypted message:{RESET} {plaintext!r}\n")


if __name__ == "__main__":
    main()
