import os
FILE_NAME = "orders.txt"
menu = {"Coffee": 3.50,"Tea": 2.50,"Croissant": 4.00,"Muffin": 3.00}

def display_menu():
    print("\n--- Current Menu ---")
    for item, price in menu.items():
        print(f"- {item}: ${price:.2f}")

def load_orders():
    orders = []
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as f:
            for line in f:
                parts = line.strip().split(",")
                if len(parts) == 3:
                    try:
                        orders.append({"item": parts[0],"quantity": int(parts[1]),"total": float(parts[2]) })
                    except ValueError:
                        continue
    return orders

order_history = load_orders()

def place_order():
    print("\n--- Place an Order ---")
    total_cost = 0.0
    items_input = input("Enter item names separated by commas: ").strip()
    
    if not items_input:
        print("No items entered.")
        return
    items_input=items_input.split(",")
    for item in items_input:
        item = item.strip().title()
        if item in menu:
            try:
                qty = int(input(f"How many {item}(s)?: "))
                if qty > 0:
                    cost = menu[item] * qty
                    total_cost += cost
                    order_history.append({"item": item, "quantity": qty, "total": cost})
                    save_order_to_file(item, qty, cost)
                    print(f"Added {qty}x {item} (${cost:.2f})")
                else:
                    print("Quantity must be at least 1.")
            except ValueError:
                print("Invalid quantity. Skipping this item.")
        else:
            print(f"Sorry, '{item}' is not on the menu.")

    print(f"\nOrder complete! Total: ${total_cost:.2f}")

def save_order_to_file(item, quantity, total):
    with open(FILE_NAME, "a") as f:
        f.write(f"{item},{quantity},{total}\n")

def orders():
    grand_total = 0
    print("--- Order History ---")
    if not order_history:
            print("No orders recorded yet.")
    else:
        order_id=1
        for order in order_history:
            print(f"{order_id}. {order['quantity']}x {order['item']} - Total: ${order['total']:.2f}")
            grand_total += order['total']
            order_id+=1
    return grand_total

while True:
    print("\n=====WELCOME TO BUTTER AND BREWS=====")
    print("1. View Menu\n2. Take New Order (Add to History)\n3. View Order History\n4. Exit")
    
    choice = input("Choose an option (1-4): ").strip()
    
    if choice == "1":
        display_menu()
            
    elif choice == "2":
        place_order()
            
    elif choice == "3":
        total=orders()
        print(f"Total Cafe Revenue: ${total:.2f}")
        
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice. Please pick a number from 1 to 4.")