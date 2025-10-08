# discount_assignment.py

def calculate_discount(price, discount_percent):
    """
    Calculates the final price after applying a discount.
    
    Args:
        price (float): The original price of the item.
        discount_percent (float): The percentage of the discount.
        
    Returns:
        float: The price after the discount if the discount is 20% or higher,
               otherwise returns the original price.
    """
    if discount_percent >= 20:
        # Calculate the amount to be discounted
        discount_amount = price * (discount_percent / 100)
        # Calculate and return the final price
        final_price = price - discount_amount
        return final_price
    else:
        # If discount is less than 20%, return the original price
        return price

# --- Main program ---

# Get user input for price and discount
original_price_input = input("Enter the original price of the item: ")
discount_percent_input = input("Enter the discount percentage: ")

# Use a try-except block to handle non-numeric input
try:
    # Convert inputs to floating-point numbers
    price = float(original_price_input)
    discount = float(discount_percent_input)
    
    # Call the function with the user's input
    final_price = calculate_discount(price, discount)
    
    # Display the result in a user-friendly format
    # The :.2f formats the number to two decimal places
    if final_price != price:
        print(f"\n✨ A {discount}% discount has been applied!")
        print(f"The final price is: ${final_price:.2f}")
    else:
        print(f"\nNo discount applied (less than 20%).")
        print(f"The final price is: ${final_price:.2f}")

except ValueError:
    print("\nError: Invalid input. Please enter numbers only.")