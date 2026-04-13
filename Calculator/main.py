from calculator import Calculator
import sys


def main():
    calculator = Calculator()
    try:
        if len(sys.argv) > 1:
            expression = " ".join(sys.argv[1:])
            sys.argv = [sys.argv[0]]
            result = calculator.evaluate(expression)
            print(f"Result: {result}")
    except ValueError as e:
        print(e)


if __name__ == "__main__":
    main()
