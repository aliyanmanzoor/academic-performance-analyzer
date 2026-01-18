def validate_marks(prompt):
    while True:
        try:
            value = float(input(prompt))
            if 0 <= value <= 100:
                return value
            print("Please enter a value between 0 and 100.")
        except ValueError:
            print("Invalid input. Please enter a number.")

def print_header(title):
    print(f"\n{'='*10} {title} {'='*10}")