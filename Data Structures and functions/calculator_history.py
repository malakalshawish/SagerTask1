from typing import Any

# This function takes a string input and attempts to convert it to a float. 
#If the conversion fails, it returns 0.0.
def safe_float(text: str) -> float:
    try:
        return float(text.strip()) #strip removed leading/trailing spaces.
    except ValueError:
        return 0.0

OPERATOR_MAP = {
    "+": "+",
    "-": "-",
    "*": "*", "x": "*", "X": "*",
    "/": "/", "÷": "/",
    "%": "%",
    "**": "**",
}

VALID_OPERATORS = set(OPERATOR_MAP.keys())

def normalise_operator(op: str) -> str | None:
    """Return the canonical operator symbol, or None if unrecognised."""
    return OPERATOR_MAP.get(op)

#performs the calculation based on the operator provided.
def do_calculation(a: float, operator: str, b: float) -> float | str:
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    elif operator == "%":
        if b != 0:
            return a % b
        else:
            return "Error: Division by zero"
    elif operator == "**":
        return a ** b
    else:
        return "Error: Invalid operator"

#The history is maintained as a list of dictionaries, where each dictionary represents a record of a calculation, including the expression, result, and a unique ID.
def add_record(history: list[dict[str, Any]], expr: tuple[float, str, float], result: float) -> dict[str, Any]:
    """_summary_
    Adds a record of the calculation to the history list.
    """
    #how it adds a record: it creates a dictionary with the expression and result, assigns it a unique ID based on the current length of the history list, and appends it to the history.
    a, operator, b = expr
    record = {
        "expr": expr,
        "a": a,
        "b": b,
        "operator": operator,
        "result": result,
        "id": len(history) + 1
    }
    history.append(record)
    return record

#a list of dict records, where each record contains the expression (a, operator, b), the result of the calculation, and a unique ID.
def list_history(history: list[dict[str, Any]]) -> None:
#list[dict[str, Any]] is a type hint indicating that the history parameter is expected to be a list of dictionaries, 
#where each dictionary has string keys and values of any type. The function returns None, indicating that it does not return any value.
    """_summary_
    Prints the history of calculations.
    """
    if not history:
        print("No history available.")
        return
    #enumerate() is a built-in function that adds a counter to an iterable and returns it as an enumerate object.
    #In this case, it is used to iterate over the history list while keeping track of the index (starting from 1).
    for i, rec in enumerate(history, start=1):
        a, op, b = rec["expr"]
        print(f"{i}. id={rec['id']} -> {a} {op} {b} = {rec['result']}")
    print("")

#The delete_by_id function iterates through the history list to find a record with the specified ID. 
#If it finds a matching record, it removes it from the list and returns True. If no matching record is found after checking the entire list, it returns False.    
def delete_by_id(history: list[dict[str, Any]], record_id: int) -> bool:
    """_summary_
    Deletes a record from the history list by its ID.
    Returns True if the record was found and deleted, False otherwise.
    """
    for i, rec in enumerate(history):
        if rec["id"] == record_id:
            history.pop(i)
            return True
    return False

#The clear_history function simply calls the clear() method on the history list, which removes all items from the list, effectively clearing the history of calculations.
def clear_history(history: list[dict[str, Any]]) -> None:
    """_summary_
    Clears the history list.
    """
    history.clear()

#The stats function takes the history of calculations and computes various statistics, such as the total number of calculations, the unique operators used, the minimum and maximum results, and the top 3 results. It then prints these statistics in a formatted manner.    
def stats(history: list[dict[str, Any]]) -> None:
    if not history:
        print("No history yet.\n")
        return

    # set demo: unique operators used
    used_ops = {rec["expr"][1] for rec in history}

    # list comprehension demo: collect results
    results = [rec["result"] for rec in history]

    # sorted demo: top 3 results
    top3 = sorted(results, reverse=True)[:3]

    print("\nStats:")
    print(f"Total calculations: {len(history)}")
    print(f"Operators used (set): {used_ops}")
    print(f"Min result: {min(results)}")
    print(f"Max result: {max(results)}")
    print(f"Top 3 results: {top3}\n")


def main() -> None:
    history: list[dict[str, Any]] = []

    print("Calculator with History")
    print("Commands: calc | history | stats | delete <id> | clear | quit\n")

    while True:
        cmd = input(">> ").strip()

        if cmd == "":
            continue

        if cmd.lower() == "quit":
            print("Goodbye!")
            break

        if cmd.lower() == "help":
            print("Commands: calc | history | stats | delete <id> | clear | quit\n")
            continue

        if cmd.lower() == "calc":
            try:
                a = safe_float(input("a: ")) #safe_float is a helper function that attempts to convert the input to a float, returning 0.0 if the conversion fails.
                raw_op = input("op (+ - * / % **): ").strip()
                op = normalise_operator(raw_op)
                if op is None:
                    print(f"Invalid operator '{raw_op}'. Use one of: + - * / x % **\n")
                    continue
                b = safe_float(input("b: "))
                result = do_calculation(a, op, b)

                if isinstance(result, str):       # error string from do_calculation
                    print(f"{result}\n")
                    continue

                expr = (a, op, b)  # tuple
                rec = add_record(history, expr, result)
                print(f"Saved: id={rec['id']} -> {a} {op} {b} = {result}\n")

            except ValueError as e:
                print(f"Input error: {e}\n")
            except ZeroDivisionError as e:
                print(f"Math error: {e}\n")
            continue

        if cmd.lower() == "history":
            list_history(history)
            continue

        if cmd.lower() == "stats":
            stats(history)
            continue

        if cmd.lower().startswith("delete"):
            parts = cmd.split()
            if len(parts) != 2:
                print("Usage: delete <id>\n")
                continue
            try:
                rid = int(parts[1])
            except ValueError:
                print("id must be an integer\n")
                continue

            #what is ok: it is a boolean variable that indicates whether the deletion was successful. 
            #The delete_by_id function returns True if a record with the specified ID was found and deleted, and False otherwise. 
            #The code then prints a message based on the value of ok to inform the user whether the deletion was successful or if no record was found for that ID.
            ok = delete_by_id(history, rid)
            print("Deleted.\n" if ok else "No record found for that id.\n")
            continue

        if cmd.lower() == "clear":
            clear_history(history)
            print("History cleared.\n")
            continue

        print("Unknown command. Type 'help'.\n")
        
if __name__ == "__main__":
    main()
