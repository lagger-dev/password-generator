import argparse
import secrets
import string


def generate(length: int, digits: bool, symbols: bool) -> str:
    alphabet = string.ascii_letters
    if digits:
        alphabet += string.digits
    if symbols:
        alphabet += "!@#$%^&*()-_=+"
    return "".join(secrets.choice(alphabet) for _ in range(length))


def main():
    parser = argparse.ArgumentParser(description="Генератор паролей")
    parser.add_argument("-l", "--length", type=int, default=16)
    parser.add_argument("--no-digits", action="store_true")
    parser.add_argument("--no-symbols", action="store_true")
    parser.add_argument("-n", "--count", type=int, default=1)
    args = parser.parse_args()

    for _ in range(args.count):
        print(generate(args.length, not args.no_digits, not args.no_symbols))


if __name__ == "__main__":
    main()
