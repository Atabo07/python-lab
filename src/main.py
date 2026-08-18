from utils import square, is_even, celsius_to_fahrenheit

def main():
    print("--- Python Lab Execution Program ---")
    try:
        # Prompt the user for an input number
        user_input = input("Enter a numeric value to calculate: ")
        number = float(user_input)
        
        # Calculate calculations using utils.py imports
        num_square = square(number)
        even_status = "Even" if is_even(number) else "Odd"
        fahrenheit_val = celsius_to_fahrenheit(number)
        
        # Print structured calculations back to the user terminal
        print(f"\nResults for input value [{number}]:")
        print(f" -> Square of the number: {num_square}")
        print(f" -> The number is classified as: {even_status}")
        print(f" -> Temperature equivalent as Celsius: {fahrenheit_val:.2f}°F")
        
    except ValueError:
        print("\n[Error]: Please ensure you input a valid numerical value.")

if __name__ == "__main__":
    main()
