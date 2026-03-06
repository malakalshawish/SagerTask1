
#CLI Calculator Implementation:

def parse_number(text: str) -> float:
    """
    Convert input text to a float.
    Raises ValueError if the input is not a number.
    """
    try:
        return float(text.strip())
    except ValueError:
        raise ValueError(f"Invalid number: {text}\n")
    
def calculate(a: float, op:str, b: float) -> float:
    """
    Perform the calculation based on the operator.
    Supported operators: +, -, *, /.
    Raises ValueError for unsupported operators or division by zero.
    """
    if op == '+':
        return a + b
    elif op == '-':
        return a - b
    elif op == '*':
        return a * b
    elif op == '/':
        if b == 0:
            raise ValueError("Cannot divide by zero.\n")
        return a / b
    else:
        raise ValueError(f"Unsupported operator: {op}\n")
    
def main():
    print("Hi, this is your CLI calculator hehe\n")
    print("Enter the operation you want the answer to:\n")
    while True:
        stripped_a = input("Enter the first number (or 'exit' to quit): ").strip()
        if stripped_a.lower() == 'exit':
            print("Goodbye!")
            break
        try:
            a = parse_number(stripped_a)
        except ValueError as e:
            print(e)
            continue

        op = input("Enter the operator (+, -, *, /): ").strip()
        if op not in ['+', '-', '*', '/']:
            print("Invalid operator. Please use +, -, *, or /.\n")
            continue

        stripped_b = input("Enter the second number: ").strip()
        try:
            b = parse_number(stripped_b)
        except ValueError as e:
            print(e)
            continue

        try:
            result = calculate(a, op, b)
            print(f"Result: {a} {op} {b} = {result}\n")
        except ValueError as e:
            print(e)

if __name__ == "__main__":
    main()
    
#to run on terminal:
#python cli_calculator.py