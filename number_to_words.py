"""
Number to Words Converter

A simple command-line program that converts integers into English words.
Supports values from negative quadrillion to positive quadrillion range
based on the configured scale list.
"""

ONES = [
    "", "One", "Two", "Three", "Four", "Five",
    "Six", "Seven", "Eight", "Nine"
]

SPECIAL = [
    "Ten", "Eleven", "Twelve", "Thirteen", "Fourteen",
    "Fifteen", "Sixteen", "Seventeen", "Eighteen", "Nineteen"
]

TENS = [
    "", "", "Twenty", "Thirty", "Forty",
    "Fifty", "Sixty", "Seventy", "Eighty", "Ninety"
]

SCALES = ["", "Thousand", "Million", "Billion", "Trillion", "Quadrillion"]


def convert_under_1000(num: int) -> str:
    """Convert a number from 0 to 999 into English words."""
    if not 0 <= num <= 999:
        raise ValueError("convert_under_1000 only accepts numbers from 0 to 999.")

    parts = []

    hundreds = num // 100
    remainder = num % 100

    if hundreds:
        parts.append(f"{ONES[hundreds]} Hundred")

    if 10 <= remainder <= 19:
        parts.append(SPECIAL[remainder - 10])
    else:
        tens_digit = remainder // 10
        ones_digit = remainder % 10

        if tens_digit:
            parts.append(TENS[tens_digit])

        if ones_digit:
            parts.append(ONES[ones_digit])

    return " ".join(parts)


def number_to_words(num: int) -> str:
    """Convert an integer into English words."""
    if num == 0:
        return "Zero"

    if num < 0:
        return "Minus " + number_to_words(-num)

    parts = []
    scale_index = 0

    while num > 0:
        if scale_index >= len(SCALES):
            return "Number too large"

        chunk = num % 1000
        if chunk:
            chunk_words = convert_under_1000(chunk)
            scale_name = SCALES[scale_index]

            if scale_name:
                parts.append(f"{chunk_words} {scale_name}")
            else:
                parts.append(chunk_words)

        num //= 1000
        scale_index += 1

    return " ".join(reversed(parts))


def get_integer_input(prompt: str = "Enter a number: ") -> int:
    """Prompt the user until a valid integer is entered."""
    while True:
        user_input = input(prompt).strip()
        try:
            return int(user_input)
        except ValueError:
            print("Please enter a valid integer.")


def main() -> None:
    """Run the command-line application."""
    number = get_integer_input()
    print(f"\n{number:,} in words:")
    print(number_to_words(number))


if __name__ == "__main__":
    main()
