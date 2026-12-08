# Python Foundations

Python is the language used to build Django applications. This lesson introduces the core building blocks.

## Variables and types

```python
name = "Arafat"
age = 25
price = 19.5
is_active = True
print(type(name), type(age), type(price), type(is_active))
```

Use descriptive `snake_case` names. Common built-in types include `int`, `float`, `str`, `bool`, `list`, `tuple`, `set`, and `dict`.

## Conditions

```python
score = 82
if score >= 80:
    result = "Excellent"
elif score >= 60:
    result = "Passed"
else:
    result = "Try again"
```

## Loops

```python
for number in range(1, 4):
    print(number)

count = 0
while count < 3:
    count += 1
```

## Functions

```python
def greet(name: str) -> str:
    return f"Hello, {name}!"
```

## Practice

1. Convert a string containing a number to an integer.
2. Write a function that returns the largest of three values.
3. Build a loop that counts even numbers from 1 to 20.

## Key takeaway

Be comfortable with variables, control flow, collections, and functions before moving to Django.