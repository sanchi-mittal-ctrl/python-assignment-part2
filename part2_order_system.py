menu = {
    "Paneer Tikka":   {"category": "Starters",  "price": 180.0, "available": True},
    "Chicken Wings":  {"category": "Starters",  "price": 220.0, "available": False},
    "Veg Soup":       {"category": "Starters",  "price": 120.0, "available": True},
    "Butter Chicken": {"category": "Mains",     "price": 320.0, "available": True},
    "Dal Tadka":      {"category": "Mains",     "price": 180.0, "available": True},
    "Veg Biryani":    {"category": "Mains",     "price": 250.0, "available": True},
    "Garlic Naan":    {"category": "Mains",     "price":  40.0, "available": True},
    "Gulab Jamun":    {"category": "Desserts",  "price":  90.0, "available": True},
    "Rasgulla":       {"category": "Desserts",  "price":  80.0, "available": True},
    "Ice Cream":      {"category": "Desserts",  "price": 110.0, "available": False},
}

inventory = {
    "Paneer Tikka":   {"stock": 10, "reorder_level": 3},
    "Chicken Wings":  {"stock":  8, "reorder_level": 2},
    "Veg Soup":       {"stock": 15, "reorder_level": 5},
    "Butter Chicken": {"stock": 12, "reorder_level": 4},
    "Dal Tadka":      {"stock": 20, "reorder_level": 5},
    "Veg Biryani":    {"stock":  6, "reorder_level": 3},
    "Garlic Naan":    {"stock": 30, "reorder_level": 10},
    "Gulab Jamun":    {"stock":  5, "reorder_level": 2},
    "Rasgulla":       {"stock":  4, "reorder_level": 3},
    "Ice Cream":      {"stock":  7, "reorder_level": 4},
}

sales_log = {
    "2025-01-01": [
        {"order_id": 1,  "items": ["Paneer Tikka", "Garlic Naan"],          "total": 220.0},
        {"order_id": 2,  "items": ["Gulab Jamun", "Veg Soup"],              "total": 210.0},
        {"order_id": 3,  "items": ["Butter Chicken", "Garlic Naan"],        "total": 360.0},
    ],
    "2025-01-02": [
        {"order_id": 4,  "items": ["Dal Tadka", "Garlic Naan"],             "total": 220.0},
        {"order_id": 5,  "items": ["Veg Biryani", "Gulab Jamun"],           "total": 340.0},
    ],
    "2025-01-03": [
        {"order_id": 6,  "items": ["Paneer Tikka", "Rasgulla"],             "total": 260.0},
        {"order_id": 7,  "items": ["Butter Chicken", "Veg Biryani"],        "total": 570.0},
        {"order_id": 8,  "items": ["Garlic Naan", "Gulab Jamun"],           "total": 130.0},
    ],
    "2025-01-04": [
        {"order_id": 9,  "items": ["Dal Tadka", "Garlic Naan", "Rasgulla"], "total": 300.0},
        {"order_id": 10, "items": ["Paneer Tikka", "Gulab Jamun"],          "total": 270.0},
    ],
}

# ─────────────────────────────────────────────────────────────
# TASK 1 — Explore the Menu
# ─────────────────────────────────────────────────────────────

# ── Part 1: Print the full menu grouped by category ──────────

# Collect unique categories while preserving insertion order
categories = []
for details in menu.values():
    if details["category"] not in categories:
        categories.append(details["category"])

for category in categories:
    print(f"===== {category} =====")
    for item_name, details in menu.items():
        if details["category"] == category:
            availability = "[Available]" if details["available"] else "[Unavailable]"
            # Left-align item name in 16 chars, price in 10 chars
            print(f"  {item_name:<16} ₹{details['price']:<8.2f} {availability}")
    print()  # blank line between categories

# ── Part 2: Menu Statistics using dictionary methods ─────────

print("=" * 40)
print("         MENU STATISTICS")
print("=" * 40)

# Total number of items on the menu
total_items = len(menu)
print(f"Total items on the menu   : {total_items}")

# Total number of available items
available_items = sum(1 for details in menu.values() if details["available"])
print(f"Total available items     : {available_items}")

# Most expensive item — using max() with a key function
most_expensive_name = max(menu, key=lambda item: menu[item]["price"])
most_expensive_price = menu[most_expensive_name]["price"]
print(f"Most expensive item       : {most_expensive_name} (₹{most_expensive_price:.2f})")

# All items priced under ₹150
print(f"\nItems priced under ₹150:")
budget_items = {name: details for name, details in menu.items() if details["price"] < 150}
for name, details in budget_items.items():
    print(f"  {name:<16} ₹{details['price']:.2f}")

print("=" *40)
# ─────────────────────────────────────────────────────────────
# TASK 2 — Cart Operations
# ─────────────────────────────────────────────────────────────

cart = []

# ── Helper: find an item in the cart by name ─────────────────
# Returns the dict entry if found, else None.
# Used by add, remove, and update so the search logic lives in
# exactly one place (DRY principle).
def find_in_cart(item_name):
    for entry in cart:
        if entry["item"] == item_name:
            return entry
    return None

# ── Helper: pretty-print the current cart state ──────────────
def print_cart(label=""):
    if label:
        print(f"  → {label}")
    if not cart:
        print("  Cart is empty.")
    else:
        for entry in cart:
            line_total = entry["quantity"] * entry["price"]
            print(f"  {entry['item']:<18} x{entry['quantity']}  ₹{line_total:.2f}")
    print()

# ── 1. Add an item to the cart ───────────────────────────────
def add_to_cart(item_name, quantity):
    # Guard 1: item must exist in the menu
    if item_name not in menu:
        print(f"  ✗ '{item_name}' does not exist in the menu.\n")
        return

    # Guard 2: item must be available
    if not menu[item_name]["available"]:
        print(f"  ✗ '{item_name}' is currently unavailable.\n")
        return

    # If already in cart → increase quantity (no duplicate entry)
    existing = find_in_cart(item_name)
    if existing:
        existing["quantity"] += quantity
        print(f"  ✓ Updated '{item_name}' quantity to {existing['quantity']}.\n")
    else:
        # New entry: store item name, quantity, and unit price
        cart.append({
            "item":     item_name,
            "quantity": quantity,
            "price":    menu[item_name]["price"]
        })
        print(f"  ✓ Added '{item_name}' x{quantity} to cart.\n")

# ── 2. Remove an item from the cart by name ──────────────────
def remove_from_cart(item_name):
    existing = find_in_cart(item_name)
    if not existing:
        print(f"  ✗ '{item_name}' is not in the cart.\n")
        return
    cart.remove(existing)
    print(f"  ✓ Removed '{item_name}' from cart.\n")

# ── 3. Update the quantity of a cart item ────────────────────
def update_quantity(item_name, new_quantity):
    existing = find_in_cart(item_name)
    if not existing:
        print(f"  ✗ '{item_name}' is not in the cart. Add it first.\n")
        return
    if new_quantity <= 0:
        # Treat zero/negative quantity as a removal
        remove_from_cart(item_name)
        return
    existing["quantity"] = new_quantity
    print(f"  ✓ '{item_name}' quantity updated to {new_quantity}.\n")

# ─────────────────────────────────────────────────────────────
# STEP-BY-STEP SIMULATION
# ─────────────────────────────────────────────────────────────

SEP = "─" * 44

print(SEP)
print("  STEP 1: Add 'Paneer Tikka' × 2")
print(SEP)
add_to_cart("Paneer Tikka", 2)
print_cart("Cart state:")

print(SEP)
print("  STEP 2: Add 'Gulab Jamun' × 1")
print(SEP)
add_to_cart("Gulab Jamun", 1)
print_cart("Cart state:")

print(SEP)
print("  STEP 3: Add 'Paneer Tikka' × 1  (duplicate → qty updates to 3)")
print(SEP)
add_to_cart("Paneer Tikka", 1)
print_cart("Cart state:")

print(SEP)
print("  STEP 4: Try to add 'Mystery Burger'  (not in menu)")
print(SEP)
add_to_cart("Mystery Burger", 1)
print_cart("Cart state (unchanged):")

print(SEP)
print("  STEP 5: Try to add 'Chicken Wings'  (unavailable)")
print(SEP)
add_to_cart("Chicken Wings", 1)
print_cart("Cart state (unchanged):")

print(SEP)
print("  STEP 6: Remove 'Gulab Jamun'")
print(SEP)
remove_from_cart("Gulab Jamun")
print_cart("Cart state:")

# ─────────────────────────────────────────────────────────────
# FINAL ORDER SUMMARY
# ─────────────────────────────────────────────────────────────

GST_RATE = 0.05

subtotal = sum(entry["quantity"] * entry["price"] for entry in cart)
gst      = subtotal * GST_RATE
total    = subtotal + gst

print("=" * 38)
print("       Order Summary")
print("=" * 38)
for entry in cart:
    line_total = entry["quantity"] * entry["price"]
    print(f"  {entry['item']:<18} x{entry['quantity']}   ₹{line_total:.2f}")
print("─" * 38)
print(f"  {'Subtotal:':<26} ₹{subtotal:>6.2f}")
print(f"  {'GST (5%):':<26} ₹{gst:>6.2f}")
print(f"  {'Total Payable:':<26} ₹{total:>6.2f}")
print("=" * 38)