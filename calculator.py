def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b

def exponent(a, b):
    return a ** b

def percentage(a, b):
    # Calculates 'a' percent of 'b'
    return (a / 100) * b

def calculate(num1, operator, num2):
    if operator == '+':
        return add(num1, num2)
    elif operator == '-':
        return subtract(num1, num2)
    elif operator == '*':
        return multiply(num1, num2)
    elif operator == '/':
        return divide(num1, num2)
    elif operator == '**':
        return exponent(num1, num2)
    elif operator == '%':
        return percentage(num1, num2)
    else:
        raise ValueError(f"Unknown operator: {operator}")
