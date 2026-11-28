supermart_name = "Obi's Supermart"
print(f"Welcome to {supermart_name}!")


client_name = input("What is your name?: ")
print(f"Hello, {client_name.title()}! Thank you for shopping with us.")

product_name = input("What are you buying?: ")
print(f"You are buying: {product_name}")

unit_price = float(input("Enter the price of one item: "))
print(f"{product_name} costs ₦{unit_price}")

quantity = int(input(f"How many of {product_name} do you want? "))
print(f"{product_name} quantity: {quantity}")

subtotal = unit_price * quantity
print(f"Subtotal: ₦{subtotal}")

if quantity >= 5:
    discount = subtotal * 0.10
else:
    discount = 0

print(f"Discount: ₦{discount}")

final_amount = subtotal - discount
print(f"Total amount to pay: ₦{final_amount}")

remainder = quantity % 2

if remainder == 0:
    quantity_type = "Even"
else:
    quantity_type = "Odd"

print(f"Quantity type: {quantity_type}")

if final_amount >= 10000:
    purchase_category = "Premium Purchase"
else:
    purchase_category = "Regular Purchase"

print(f"Purchase category: {purchase_category}")

membership_status = input("Do you have a membership card? (yes/no): ").strip().lower()
has_membership = membership_status == "yes"

if (final_amount >= 5000 and quantity >= 3) or has_membership:
    free_delivery = "Yes"
else:
    free_delivery = "No"

print(f"Free delivery: {free_delivery}")

if not has_membership:
    print("You do not have a membership card.")


    print()
print("=" * 20)
print(f"{supermart_name} - SALES RECEIPT")
print("=" * 20)
print(f"Customer: {client_name.title()}")
print(f"Product: {product_name.title()}")
print(f"Unit price: ₦{unit_price:,.2f}")
print(f"Quantity: {quantity}")
print("-" * 20)
print(f"Subtotal: ₦{subtotal:,.2f}")
print(f"Discount: ₦{discount:,.2f}")
print(f"Amount payable: ₦{final_amount:,.2f}")
print("-" * 20)
print(f"Quantity type: {quantity_type}")
print(f"Purchase category: {purchase_category}")
print(f"Free delivery: {free_delivery}")
print(f"Membership card: {'Yes' if has_membership else 'No'}")
print("=" * 20)
print("Thank you for shopping with us!")
