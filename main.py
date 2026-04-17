def calculate_due():
    try:
        # Ask for total bill amount
        bill_amount = float(input("Enter the total bill amount: "))

        # Ask for amount paid
        paid_amount = float(input("Enter the amount paid: "))

        # Calculate due
        due_amount = bill_amount - paid_amount

        if due_amount < 0:
            print("Error: Paid amount cannot exceed bill amount.")
        else:
            print(f"Customer's due amount = {due_amount}")

    except ValueError:
        # Handle invalid input
        print("Error: Please enter valid numeric values.")

# Run the function
calculate_due()
