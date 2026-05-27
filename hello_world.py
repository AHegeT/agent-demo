import sys

def hello(name):
    print(f"Hello, {name}!")

def goodbye(name):
    print(f"Goodbye, {name}!")

name = sys.argv[1] if len(sys.argv) > 1 else "World"
hello(name)
goodbye(name)
