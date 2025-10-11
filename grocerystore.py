# Store data
items_for_sale = ("milk", "bread", "mirror", "pen")
items_price = {
    "milk": 5,
    "bread": 2,
    "mirror": 15,
    "pen": 3
}
user_shopping_cart = []
customers = set()

# Asking for a customer name
while True:
    customer_name = input("Enter your name:\n").strip().title()
    customers.add(customer_name)
    print(f"\nWelcome, {customer_name}!\n")
    break  # ✅ stop asking once we get their name

# Showing available items
while True:
    customer_lookup = input("Enter an item for price lookup (type 'done' to start shopping):\n").strip().lower()

    if customer_lookup == "done":
        break
    elif customer_lookup in items_price:
        print(f"{customer_lookup.title()} costs ${items_price[customer_lookup]}")
    else:
        print("⚠️ Item not found")

# Shopping loop
while True:
    action = input("\nType 'add' to add an item, 'remove' to remove an item, or 'done' to finish shopping:\n").strip().lower()

    if action == "done":
        break

    elif action == "add":
        item_to_add = input("Enter the item you want to add:\n").strip().lower()
        if item_to_add in items_for_sale:
            user_shopping_cart.append(item_to_add)
            print(f"✅ {item_to_add.title()} added. Current cart: {user_shopping_cart}")
        else:
            print("⚠️ Item not available")

    elif action == "remove":
        item_to_remove = input("Enter the item you want to remove:\n").strip().lower()
        if item_to_remove in user_shopping_cart:
            user_shopping_cart.remove(item_to_remove)
            print(f"❌ {item_to_remove.title()} removed. Current cart: {user_shopping_cart}")
        else:
            print("⚠️ Item not in your cart")

    else:
        print("⚠️ Invalid action. Please type 'add', 'remove', or 'done'.")

# Calculate total
total = sum(items_price[item] for item in user_shopping_cart)

# Final summary
print("\n🛒 Shopping Summary:")
print(f"Customer: {customer_name}")
print(f"Final cart: {[item.title() for item in user_shopping_cart]}")
print(f"Total cost: ${total}")
print(f"All customers today: {customers}")
