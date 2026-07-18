"""
Password Strength Checker
Author: Ritesh Sharma
"""

from rich.console import Console
from rich.table import Table

from utils.checker import (
    check_length,
    check_uppercase,
    check_lowercase,
    check_digit,
    check_special,
    calculate_score,
)

from utils.entropy import calculate_entropy
from utils.common import is_common_password

console = Console()


def main():
    console.print("=" * 55, style="cyan")
    console.print(
        "PASSWORD STRENGTH CHECKER",
        style="bold green",
        justify="center",
    )
    console.print("=" * 55, style="cyan")

    password = console.input(
        "\n[bold cyan]Enter Password: [/]"
    )

    table = Table(title="Password Analysis")

    table.add_column("Rule")
    table.add_column("Result")

    length = check_length(password)
    upper = check_uppercase(password)
    lower = check_lowercase(password)
    digit = check_digit(password)
    special = check_special(password)

    table.add_row(
        "Length (8+)",
        "✅ PASS" if length else "❌ FAIL"
    )

    table.add_row(
        "Uppercase",
        "✅ PASS" if upper else "❌ FAIL"
    )

    table.add_row(
        "Lowercase",
        "✅ PASS" if lower else "❌ FAIL"
    )

    table.add_row(
        "Digit",
        "✅ PASS" if digit else "❌ FAIL"
    )

    table.add_row(
        "Special Character",
        "✅ PASS" if special else "❌ FAIL"
    )

    console.print(table)

    score = calculate_score(
        length,
        upper,
        lower,
        digit,
        special,
    )

    console.print(f"\nScore : {score}/5")

    entropy = calculate_entropy(password)

    console.print(f"Entropy : {entropy:.2f} bits")

    if is_common_password(password):
        console.print(
            "\n⚠ WARNING: Common Password Detected!",
            style="bold red",
        )

    if score == 5:
        console.print(
            "\nStrength : VERY STRONG",
            style="bold green",
        )

    elif score == 4:
        console.print(
            "\nStrength : STRONG",
            style="green",
        )

    elif score == 3:
        console.print(
            "\nStrength : MEDIUM",
            style="yellow",
        )

    else:
        console.print(
            "\nStrength : WEAK",
            style="red",
        )


if __name__ == "__main__":
    main()