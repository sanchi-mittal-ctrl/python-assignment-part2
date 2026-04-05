# 🍽️ Restaurant Order Management System

A Python project that simulates a real-world restaurant backend using only core data structures — `list`, `dict`, and nested combinations of both. No external libraries, no databases, no frameworks.

---

## 📁 Project Structure

```
restaurant_task1.py   → Task 1: Menu exploration and statistics
restaurant_task2.py   → Task 2: Cart operations and order summary
restaurant_task3_4.py → Task 3: Inventory tracker + Task 4: Sales log analysis
```

---

## 📦 Requirements

- Python 3.7 or above
- No third-party libraries needed
- Only built-in modules used: `copy`

---

## ▶️ How to Run

```bash
# Task 1
python restaurant_task1.py

# Task 2
python restaurant_task2.py

# Tasks 3 and 4
python restaurant_task3_4.py
```

---

## 📋 Task Breakdown

### Task 1 — Explore the Menu
- Prints the full menu grouped by category (Starters → Mains → Desserts)
- Computes menu statistics:
  - Total items and total available items
  - Most expensive item
  - All items priced under ₹150

**Key concepts:** `dict.values()`, `dict.items()`, `max()` with a key function, dictionary comprehension

---

### Task 2 — Cart Operations
Simulates a customer placing an order with a live cart.

- `add_to_cart(item, qty)` — validates existence and availability; updates quantity if item already in cart
- `remove_from_cart(item)` — removes by name with a not-found guard
- `update_quantity(item, qty)` — mutates in place; treats `≤ 0` as removal
- Prints cart state after every operation
- Generates a final Order Summary with 5% GST applied

**Key concepts:** list of dicts, guard clauses, DRY helper functions, f-string formatting

**Sample output:**
```
========== Order Summary ==========
Paneer Tikka       x3    ₹540.00
------------------------------------
Subtotal:                ₹540.00
GST (5%):                ₹ 27.00
Total Payable:           ₹567.00
====================================
```

---

### Task 3 — Inventory Tracker with Deep Copy
- Deep copies `inventory` into `inventory_backup` before any changes
- Proves independence by mutating the live dict and comparing both
- Restores inventory to original state before continuing
- Deducts cart quantities from stock; never goes below 0
- Prints reorder alerts for items at or below their reorder level
- Final side-by-side comparison shows exactly what changed

**Key concepts:** `copy.deepcopy()` vs shallow copy, in-place mutation, partial fulfilment logic

**Why deepcopy matters here:**
```
inventory = {"Paneer Tikka": {"stock": 10}}

# shallow copy — inner dict is still shared
backup = inventory.copy()
inventory["Paneer Tikka"]["stock"] = 99
print(backup["Paneer Tikka"]["stock"])  # 99 — backup is corrupted!

# deep copy — fully independent at every level
backup = copy.deepcopy(inventory)
inventory["Paneer Tikka"]["stock"] = 99
print(backup["Paneer Tikka"]["stock"])  # 10 — backup is safe ✓
```

---

### Task 4 — Daily Sales Log Analysis
- Computes total revenue per day using a reusable `revenue_per_day()` function
- Finds the best-selling day using `max()` over daily revenue
- Counts how many orders each item appears in (not total quantity) and ranks them
- Adds a new day (`2025-01-05`) and reprints all stats to confirm they update
- Prints a numbered list of all orders across all days using `enumerate(start=1)`

**Key concepts:** nested dict/list traversal, `dict.get()` for safe counting, `enumerate`, flattening nested structures

**Most ordered item logic:**
```python
# Counts order appearances, not total quantities
item_order_count[item] = item_order_count.get(item, 0) + 1
```
This means an item ordered once across 5 different orders ranks higher
than one ordered 3 times in a single order — which is the correct
measure of popularity.

---

## 🗂️ Data Overview

| Variable | Type | Description |
|---|---|---|
| `menu` | `dict of dicts` | Item name → category, price, availability |
| `inventory` | `dict of dicts` | Item name → stock count, reorder level |
| `sales_log` | `dict of lists of dicts` | Date → list of orders (id, items, total) |
| `cart` | `list of dicts` | Active order (item, quantity, unit price) |

---

## 💡 Design Decisions

**`find_in_cart()` helper** — All three cart functions (add, remove, update) call this single search function instead of each writing their own loop. One place to change if the cart structure ever changes.

**Price stored at add-time** — Each cart entry stores the unit price at the moment of adding, not a live reference to the menu. This protects against menu price changes affecting an in-progress order.

**`GST_RATE = 0.05` as a constant** — Named at the top rather than buried as `* 0.05` inline. If the rate changes, there is exactly one place to update it.

**`revenue_per_day()` as a function** — Called twice in Task 4 (before and after adding Jan 5). Wrapping it means zero code duplication and a guaranteed consistent calculation both times.

---

## 📊 Sample Results

| Metric | Value |
|---|---|
| Most expensive item | Butter Chicken — ₹320.00 |
| Items under ₹150 | Veg Soup, Garlic Naan, Gulab Jamun, Rasgulla, Ice Cream |
| Best-selling day | 2025-01-03 — ₹960.00 |
| Most ordered item | Garlic Naan — 5 orders |
| Cart total (with GST) | ₹567.00 |
