# Ask the user to enter a page number
page_input = input("Enter the page number: ")

# Check if the input is a positive integer
if page_input.isdigit():
    page_number = int(page_input)

    # Check if the number is greater than zero
    if page_number > 0:
        # Determine if it's even or odd
        if page_number % 2 == 0:
            print(f"Page {page_number} is valid and EVEN.")
        else:
            print(f"Page {page_number} is valid and ODD.")
    else:
        print("Error: Page number must be greater than zero.")
else:
    print("Error: Invalid input. Please enter a positive integer.")