def greeting(name):
    return f"Hello, {name}!"

print(greeting("Agnes"))  # Hello, Agnes!

def greeting_with_default_name(name="world"):
    return f"Hello, {name}!"

print(greeting_with_default_name())  # Hello, world!

double = lambda x: x * 2
print(double(5))  # 10