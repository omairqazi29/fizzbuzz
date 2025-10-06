# FizzBuzz CLI

A command-line implementation of the classic FizzBuzz programming challenge with customizable rules.

## Usage

```bash
python3 fizzbuzz.py 15
```

Output:
```
1
2
Fizz
4
Buzz
Fizz
7
8
Fizz
Buzz
11
Fizz
13
14
FizzBuzz
```

## Features

- Classic FizzBuzz generation for any range
- Customizable divisors for Fizz and Buzz
- Custom words instead of "Fizz" and "Buzz"
- Single-line comma-separated output option
- Zero dependencies

## Options

```
fizzbuzz.py count              # Generate sequence up to count
  --fizz N                     # Custom Fizz divisor (default: 3)
  --buzz N                     # Custom Buzz divisor (default: 5)
  --fizz-word WORD             # Custom Fizz word
  --buzz-word WORD             # Custom Buzz word
  --oneline                    # Output on single line
```

## Examples

```bash
# Classic FizzBuzz
python3 fizzbuzz.py 15

# Custom divisors
python3 fizzbuzz.py 100 --fizz 4 --buzz 7

# Custom words
python3 fizzbuzz.py 30 --fizz-word Foo --buzz-word Bar

# Single line output
python3 fizzbuzz.py 20 --oneline
```

## Installation

```bash
chmod +x fizzbuzz.py
./fizzbuzz.py 15
```
