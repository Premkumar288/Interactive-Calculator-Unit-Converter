
# Project 1: Interactive Calculator & Unit Converter
# Python Programming - InternCircle


# Conversion factors
CONVERSION_FACTORS = {
    "km_to_miles": 0.621371,
    "kg_to_pounds": 2.20462
}


# Read numbers safely
def read_number(prompt):
    while True:
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input! Please enter a number.")


# Addition
def add(a, b):
    return a + b


# Subtraction
def subtract(a, b):
    return a - b


# Multiplication
def multiply(a, b):
    return a * b


# Division
def divide(a, b):
    if b == 0:
        return "Cannot divide by zero."
    return a / b


# Kilometres to Miles
def km_to_miles(km):
    return km * CONVERSION_FACTORS["km_to_miles"]


# Celsius to Fahrenheit
def celsius_to_fahrenheit(c):
    return c * 9 / 5 + 32


# Kilograms to Pounds
def kg_to_pounds(kg):
    return kg * CONVERSION_FACTORS["kg_to_pounds"]


# Main calculator program
def main():

    while True:

        print("\n================================")
        print("   INTERACTIVE CALCULATOR")
        print("================================")
        print("1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")
        print("5. Unit Converter")
        print("6. Quit")
        print("================================")

        choice = input("Choose an option (1-6): ").strip()

        # Quit
        if choice == "6":
            print("Thank you for using the calculator!")
            print("Goodbye!")
            break

        # Arithmetic operations
        elif choice in ("1", "2", "3", "4"):

            a = read_number("Enter first number: ")
            b = read_number("Enter second number: ")

            if choice == "1":
                print("Result:", add(a, b))

            elif choice == "2":
                print("Result:", subtract(a, b))

            elif choice == "3":
                print("Result:", multiply(a, b))

            elif choice == "4":
                print("Result:", divide(a, b))

        # Unit converter
        elif choice == "5":

            print("\n================================")
            print("        UNIT CONVERTER")
            print("================================")
            print("1. Kilometres to Miles")
            print("2. Celsius to Fahrenheit")
            print("3. Kilograms to Pounds")
            print("================================")

            unit = input("Choose conversion (1-3): ").strip()

            if unit == "1":
                value = read_number("Enter kilometres: ")
                result = km_to_miles(value)
                print("Result:", result, "miles")

            elif unit == "2":
                value = read_number("Enter Celsius: ")
                result = celsius_to_fahrenheit(value)
                print("Result:", result, "Fahrenheit")

            elif unit == "3":
                value = read_number("Enter kilograms: ")
                result = kg_to_pounds(value)
                print("Result:", result, "pounds")

            else:
                print("Invalid conversion option!")

        # Invalid menu input
        else:
            print("Invalid choice! Please select between 1 and 6.")


# Run the program
if __name__ == "__main__":
    main()
