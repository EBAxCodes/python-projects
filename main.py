"""
🎬 Concession Stand System - Extended Edition.
Author: EBAxCodes
A fully featured concession stand system with categorized menus,order,validation,quantity handling,
item searching and receipt generation.
"""

# ===============================================
# 📌 FUNCTION DEFINITIONS
# ===============================================
def display_menu(menu):
    """Displays the full categorized menu."""
    print("🎬 WELCOME TO EBAxCODES CINEMA CONCESSION STAND 🎬")
    print("=" * 55)

    for category , items in menu.items ():
        print(f"\n{category}")
        print("-" * len(category))
        for item, price in items.items():
            print(f"{item:<20} ${price: .2f}")
    print()

def find_item(menu, item_name):
    """Searches for an item across all the categories."""
    for catogory, items in menu.items():
        if item_name in items:
            return True, items[item_name]
    return False, None

def take_order(menu):
    """Handles the full ordering process from the user."""
    order_list = []
    order_total = 0

    while True:
        choice = input("\nEnter item name (or 'done' to finish):").title()
        if choice == "Done":
            break
        
        found, price = find_item (menu, choice)

        if not found:
            print("❌ Item not found in the menu.")
            continue
        
        try:
            quantity = int(input(f"How many {choice}s would you like?"))
            if quantity <= 0:
                print("⚠️ Quantity must be a positive number.")
                continue
        except ValueError:
            print("❌ Please enter a valid number.")
            continue
        cost = quantity * price
        order_list.append((choice, quantity , cost))
        order_total += cost
        
        print(f"✅ Added {quantity} ⨉ {choice} - ${cost: .2f}")
    return order_list, order_total

def print_receipt(order_list, total):
    """Prints a formatted receipt and applies optional discounts."""
    print("\n📃 YOUR RECIPT")
    print("=" * 30)

    for item, quantity , cost in order_list:
        print(f"{item:<15} ⨉ {quantity:<2} ${cost: .2f}")
        
    print("-" * 30)

    if total > 50:
        print("🎉 You earned a 15% discount for your big order!")
        total *= 0.85
        print(f"TOTAL: ${total: .2f}")
        print("\n🙏 Thank you for visiting EBAxCODES Concession Stand!\n")

# ===========================================
# 🎬 MAIN PROGRAM
#============================================

def main():
    menu = {
        "🍿 Snacks": {
            "Popcorn": 5.00,
            "Nachos": 4.50,
            "Hotdog": 4.00,
            "Fries": 3.50,
            "Pretzel": 3.00
        },
        "🍹 Drinks": {
            "Soda": 2.50,
            "Water": 1.50,
            "Iced Tea": 2.00,
            "Milkshake": 3.50,
            "Energy Drink":4.00
        },
        " 🍬 Sweets": {
            "Candy": 2.00,
            "Chocolate Bar": 2.50,
            "Ice Cream": 3.00,
            "Doughnut": 2.20,
            "Cupcake": 2.80
        },
        "🍕 Meals":{
            "Pizza Slice": 5.00,
            "Burger": 6.50,
            "Chicken Wrap": 5.50,
            "Salad": 4.00,
            "Hot Wings": 6.00
        }
    }
    display_menu(menu)
    order_list, total = take_order(menu)

    if not order_list:
        print("\nNo items ordered. Exiting...")
        return
    
    print_receipt(order_list, total)

# Run program
if __name__ == "__main__":
    main()