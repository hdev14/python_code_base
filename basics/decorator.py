def greeting_decorator(func):
    def wrapper(*args, **kwargs):
        print("Greetings!")
        return func(*args, **kwargs)
    return wrapper

@greeting_decorator
def hello(name):
    print(f"Hello, {name}!")

hello("World")  # Greetings! Hello, World!