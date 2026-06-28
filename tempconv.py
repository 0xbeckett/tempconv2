#!/usr/bin/env python3
"""tempconv2 - convert Celsius to Fahrenheit."""
import argparse
import sys


def c_to_f(celsius: float) -> float:
    return celsius * 9 / 5 + 32


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        prog="tempconv",
        description="Convert a temperature from Celsius to Fahrenheit.",
    )
    parser.add_argument("celsius", type=float, help="temperature in degrees Celsius")
    parser.add_argument(
        "-r", "--round", type=int, default=2, metavar="N",
        help="round the result to N decimal places (default: 2)",
    )
    args = parser.parse_args(argv)

    fahrenheit = round(c_to_f(args.celsius), args.round)
    print(f"{args.celsius}°C = {fahrenheit}°F")
    return 0


if __name__ == "__main__":
    sys.exit(main())
