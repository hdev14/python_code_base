try:
    result = 10 / 0
except ZeroDivisionError as e:
    print(e)
    print("ZeroDivisionError: You cannot divide by zero.")


def divide_numbers(a, b):
    if b == 0:
        raise ValueError("ValueError: The divisor cannot be zero.")
    return a / b

try:
    print(divide_numbers(10, 0))
except ValueError as e:
    print(e)