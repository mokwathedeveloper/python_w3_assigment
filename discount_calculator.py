# This function calculates the final price after applying a discount.
def calculate_discount(price, discount_percent):
    # Check if the discount is 20% or higher.
    if discount_percent >= 20:
        # Calculate the amount to be discounted.
        discount_amount = price * (discount_percent / 100)
        # Calculate the final price by subtracting the discount amount.
        final_price = price - discount_amount
        # Return the final price.
        return final_price
    else:
        # If the discount is less than 20%, return the original price.
        return price

# This part of the script gets input from the user.
# Get the original price from the user and convert it to a number (float).
original_price = float(input("Enter the original price of the item: "))
# Get the discount percentage from the user and convert it to a number (float).
discount_percent = float(input("Enter the discount percentage: "))

# Call the function to calculate the final price.
final_price = calculate_discount(original_price, discount_percent)

# Print the final price.
print("The final price is:", final_price)
