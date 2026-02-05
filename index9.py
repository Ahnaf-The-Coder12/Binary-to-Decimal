while True:
    binary_input = input("Enter your Binary: ")
    
    try:
        decimal_output = int(binary_input, 2)
        print("Decimal : ", decimal_output)
        print()
    except ValueError:
        print("Invalid input! Please enter only 0s and 1s.")
        break