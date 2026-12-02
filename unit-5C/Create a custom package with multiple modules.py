Package layout:

mypackage/
  __init__.py
  greetings.py
  calc.py
mypackage/greetings.py:

def hello(name):
    return f"Hello, {name}"
mypackage/calc.py:

def add(a, b):
    return a + b
mypackage/__init__.py: (can be empty)

Main file Unit-5C_Task-3_Custom_Package.py:

# Example solution: custom package with multiple modules
from mypackage.greetings import hello
from mypackage.calc import add

print(hello("Anu"))
print("Sum:", add(2, 3))