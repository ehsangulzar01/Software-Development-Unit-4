"""Unit 4 Prepare - Task 1: Basic arithmetic operations, data types, and user input."""

import sys


def get_float(prompt: str, allow_zero: bool = True) -> float:
    """Prompt the user until a valid numeric value is entered."""
    while True:
        raw_value = input(prompt).strip()
        try:
            value = float(raw_value)
        except ValueError:
            print("Invalid input. Please enter a numeric value.")
            continue

        if not allow_zero and value == 0:
            print("Value cannot be zero. Please enter another number.")
            continue

        return value


def demonstrate_arithmetic() -> None:
    """Declare numeric variables and display basic arithmetic results."""
    print("=== 1. Basic Arithmetic Operations ===")
    num_a = 15
    num_b = 4

    print(f"num_a = {num_a}, num_b = {num_b}")
    print(f"Addition:       {num_a} + {num_b} = {num_a + num_b}")
    print(f"Subtraction:    {num_a} - {num_b} = {num_a - num_b}")
    print(f"Multiplication: {num_a} * {num_b} = {num_a * num_b}")
    print(f"Division:       {num_a} / {num_b} = {num_a / num_b:.2f}")


def demonstrate_data_types() -> None:
    """Explore integers, floats, strings, and booleans in Python."""
    print("\n=== 2. Exploring Data Types ===")
    item_count = 10
    unit_price = 12.5
    product_name = "Notebook"
    in_stock = True

    samples = [
        ("item_count", item_count),
        ("unit_price", unit_price),
        ("product_name", product_name),
        ("in_stock", in_stock),
    ]
    for name, value in samples:
        print(f"{name}: {value!r} (type: {type(value).__name__})")

    total_cost = item_count * unit_price
    label = product_name + "s"
    print(f"int * float -> {total_cost} ({type(total_cost).__name__})")
    print(f"str + str   -> {label!r} ({type(label).__name__})")
    print(f"bool check  -> in_stock and (item_count > 0) = {in_stock and item_count > 0}")


def run_user_input_task() -> None:
    """Store user input in variables, perform arithmetic, and display results."""
    print("\n=== 3. User Input and Variable Manipulation ===")
    user_name = input("Enter your name: ").strip() or "Student"
    first_number = get_float("Enter the first number: ")
    second_number = get_float("Enter the second number (non-zero for division): ", allow_zero=False)

    sum_result = first_number + second_number
    diff_result = first_number - second_number
    prod_result = first_number * second_number
    div_result = first_number / second_number

    print(f"\nResults for {user_name}:")
    print(f"  {first_number:g} + {second_number:g} = {sum_result:g}")
    print(f"  {first_number:g} - {second_number:g} = {diff_result:g}")
    print(f"  {first_number:g} * {second_number:g} = {prod_result:g}")
    print(f"  {first_number:g} / {second_number:g} = {div_result:.2f}")


def main() -> None:
    """Execute all sections of Unit 4 Prepare - Task 1."""
    demonstrate_arithmetic()
    demonstrate_data_types()
    run_user_input_task()

    if sys.stdin.isatty():
        input("\nPress Enter to exit...")


if __name__ == "__main__":
    main()
