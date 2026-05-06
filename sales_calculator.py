# Constants
TAX_RATE = 0.10  # 10% sales tax
DISCOUNT_THRESHOLD = 50000  # Minimum amount to qualify for discount
DISCOUNT_RATE = 0.05  # 5% discount for bulk purchases


# Function 1: Calculate item total
def calculate_item_total(price, quantity):
    item_total = price * quantity
    return item_total


# Function 2: Apply discount if eligible
def apply_discount(subtotal):
    if subtotal >= DISCOUNT_THRESHOLD:
        discount_amount = subtotal * DISCOUNT_RATE
        final_subtotal = subtotal - discount_amount
        print(f"\n*** Bulk purchase discount applied: Le {discount_amount:,.2f} ***")
        return discount_amount, final_subtotal
    else:
        discount_amount = 0
        final_subtotal = subtotal
        return discount_amount, final_subtotal


# Function 3: Calculate tax
def calculate_tax(amount):
    tax = amount * TAX_RATE
    return tax


# Main function
def main():
    # Display welcome header
    print("=" * 50)
    print("   BUSINESS SALES CALCULATOR")
    print("   Community Market")
    print("=" * 50)
    print(f"Tax Rate: {TAX_RATE * 100}%")
    print(f"Discount: {DISCOUNT_RATE * 100}% off purchases over Le {DISCOUNT_THRESHOLD:,.0f}")
    print("-" * 50)

    # Initialize variables
    subtotal_before_discount = 0
    item_count = 0

    # Input loop - get items from user
    while True:
        print(f"\n--- Item #{item_count + 1} ---")

        # Get price with validation
        while True:
            try:
                price = float(input("Enter item price (Le): "))
                if price > 0:
                    break
                else:
                    print("Price must be greater than zero. Please try again.")
            except ValueError:
                print("Invalid input! Please enter a number.")

        # Get quantity with validation
        while True:
            try:
                quantity = int(input("Enter quantity: "))
                if quantity > 0:
                    break
                else:
                    print("Quantity must be at least 1. Please try again.")
            except ValueError:
                print("Invalid input! Please enter a whole number.")

        # Calculate item total
        item_total = calculate_item_total(price, quantity)
        subtotal_before_discount = subtotal_before_discount + item_total
        item_count = item_count + 1

        # Display item total with formatting
        print(f"Item total: Le {item_total:,.2f}")

        # Ask if user wants to add more items
        while True:
            more_items = input("\nAdd another item? (y/n): ").lower()
            if more_items == 'y' or more_items == 'yes':
                break
            elif more_items == 'n' or more_items == 'no':
                break
            else:
                print("Please enter 'y' for yes or 'n' for no.")

        if more_items == 'n' or more_items == 'no':
            break

    # Check if any items were entered
    if item_count == 0:
        print("\nNo items entered. Exiting program.")
        return

    # Display sales summary
    print("\n" + "=" * 50)
    print("                 SALES SUMMARY")
    print("=" * 50)
    print(f"Total items purchased: {item_count}")
    print(f"Subtotal (before discount): Le {subtotal_before_discount:,.2f}")

    # Apply discount
    discount_amount, subtotal_after_discount = apply_discount(subtotal_before_discount)

    # Calculate tax
    tax_amount = calculate_tax(subtotal_after_discount)

    # Calculate grand total
    grand_total = subtotal_after_discount + tax_amount

    # Display final amounts
    print(f"Discount amount: Le {discount_amount:,.2f}")
    print(f"Subtotal (after discount): Le {subtotal_after_discount:,.2f}")
    print(f"Tax ({TAX_RATE * 100}%): Le {tax_amount:,.2f}")
    print("-" * 50)
    print(f"GRAND TOTAL: Le {grand_total:,.2f}")
    print("-" * 50)

    # Payment processing
    print("\n--- Payment ---")
    while True:
        try:
            cash_received = float(input("Cash received (Le): "))

            if cash_received < grand_total:
                print(f"Insufficient! You need Le {grand_total - cash_received:,.2f} more.")
                continue
            else:
                change = cash_received - grand_total
                print(f"Change: Le {change:,.2f}")
                break
        except ValueError:
            print("Invalid input! Please enter a number.")

    # Thank you message
    print("\n" + "=" * 50)
    print("   THANK YOU FOR YOUR BUSINESS!")
    print("   Have a great day!")
    print("=" * 50)


# Run the program
if __name__ == "__main__":
    main()