#!/usr/bin/env python3
"""
FizzBuzz CLI - A classic programming challenge as a command-line tool
"""

import argparse
import sys


def fizzbuzz(n, fizz=3, buzz=5, fizz_word="Fizz", buzz_word="Buzz"):
    """Generate FizzBuzz sequence up to n"""
    results = []
    for i in range(1, n + 1):
        output = ""
        if i % fizz == 0:
            output += fizz_word
        if i % buzz == 0:
            output += buzz_word
        results.append(output or str(i))
    return results


def main():
    parser = argparse.ArgumentParser(
        description="Generate FizzBuzz sequences with customizable rules",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  fizzbuzz.py 15              # Classic FizzBuzz 1-15
  fizzbuzz.py 100 --fizz 4    # Custom Fizz divisor
  fizzbuzz.py 50 --buzz 7     # Custom Buzz divisor
  fizzbuzz.py 30 --fizz-word Foo --buzz-word Bar
        """
    )

    parser.add_argument(
        "count",
        type=int,
        help="Generate FizzBuzz sequence up to this number"
    )
    parser.add_argument(
        "--fizz",
        type=int,
        default=3,
        help="Fizz divisor (default: 3)"
    )
    parser.add_argument(
        "--buzz",
        type=int,
        default=5,
        help="Buzz divisor (default: 5)"
    )
    parser.add_argument(
        "--fizz-word",
        type=str,
        default="Fizz",
        help="Word for Fizz (default: Fizz)"
    )
    parser.add_argument(
        "--buzz-word",
        type=str,
        default="Buzz",
        help="Word for Buzz (default: Buzz)"
    )
    parser.add_argument(
        "--oneline",
        action="store_true",
        help="Output on single line, comma-separated"
    )

    args = parser.parse_args()

    if args.count <= 0:
        print("Error: count must be positive", file=sys.stderr)
        sys.exit(1)

    if args.fizz <= 0 or args.buzz <= 0:
        print("Error: divisors must be positive", file=sys.stderr)
        sys.exit(1)

    results = fizzbuzz(args.count, args.fizz, args.buzz, args.fizz_word, args.buzz_word)

    if args.oneline:
        print(", ".join(results))
    else:
        for result in results:
            print(result)


if __name__ == "__main__":
    main()
