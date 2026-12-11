def calculate(a, b, op):
    if op == '+':
        return a + b
    if op == '-':
        return a - b
    raise ValueError('Unknown operator')
print(calculate(8, 3, '+'))
