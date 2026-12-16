"""
Week 1 Hands-On: Basic Python Programs
--------------------------------------
1. Metric Temperature Unit Converter (Celsius -> Fahrenheit & Kelvin)
2. Multi-Operation Arithmetic Calculator with Zero-Division Guard
"""


def convert_temperature(celsius: float) -> dict:
    """Convert Celsius to Fahrenheit and Kelvin."""
    fahrenheit = (celsius * 9 / 5) + 32
    kelvin = celsius + 273.15
    return {
        "celsius": celsius,
        "fahrenheit": round(fahrenheit, 2),
        "kelvin": round(kelvin, 2),
    }


def execute_arithmetic(a: float, b: float, operator: str):
    """Perform basic arithmetic (+, -, *, /) with zero-division protection."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        return a / b if b != 0 else "Error: Division by Zero"
    return "Unsupported Operator"


def main() -> None:
    print("=== 1. Temperature Converter ===")
    for c in [0.0, 28.5, 100.0]:
        print(f"Input {c} °C -> {convert_temperature(c)}")

    print("\n=== 2. Arithmetic Calculator ===")
    for op in ["+", "-", "*", "/"]:
        print(f"12 {op} 4 = {execute_arithmetic(12, 4, op)}")
    print(f"12 / 0 = {execute_arithmetic(12, 0, '/')}")


if __name__ == "__main__":
    main()

