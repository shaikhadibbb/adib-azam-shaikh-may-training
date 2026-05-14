"""
Q3 - Shopping Cart with Default & Mutable Pitfall
Topics: default parameters, mutable vs immutable, function arguments,
        list/dict, loops
"""

# ============================================================
# Part A — Spot the Bug
# ============================================================
print("=== Part A: Spot the Bug ===\n")


def add_item_buggy(item, cart=[]):
    cart.append(item)
    return cart


print(add_item_buggy("apple"))       # ['apple']
print(add_item_buggy("banana"))      # ['apple', 'banana']  <-- BUG!
print(add_item_buggy("milk", cart=["bread"]))  # ['bread', 'milk']
print(add_item_buggy("eggs"))        # ['apple', 'banana', 'eggs']  <-- BUG!

# Explanation:
# The default value cart=[] is created ONCE when the function is defined,
# NOT each time the function is called. So every call that doesn't pass
# a cart shares the SAME list object. "apple" and "banana" accumulate in
# that shared list. When we pass cart=["bread"], a NEW list is used for
# that one call, but the next call without a cart goes back to the
# original shared default — which already has ['apple', 'banana'] in it,
# so "eggs" gets appended there too.


# ============================================================
# Part B — Fix It
# ============================================================
print("\n=== Part B: Fixed Version ===\n")


def add_item(item, cart=None):
    """
    Fixed version: uses None as the default and creates a fresh
    list inside the function body when no cart is provided.
    """
    if cart is None:
        cart = []
    cart.append(item)
    return cart


print(add_item("apple"))        # ['apple']
print(add_item("banana"))       # ['banana']       — fresh list each time!
print(add_item("milk", cart=["bread"]))  # ['bread', 'milk']
print(add_item("eggs"))         # ['eggs']          — independent!


# ============================================================
# Part C — Build the Cart
# ============================================================
print("\n=== Part C: Complete Shopping Cart ===\n")


def create_cart(owner, discount=0):
    """
    Creates and returns a new shopping cart dictionary.
    discount is an immutable default (int) — safe, because ints
    can't be mutated in place.
    """
    return {
        "owner": owner,
        "items": [],
        "discount": discount,
    }


def add_to_cart(cart, name, price, qty=1):
    """
    Appends an item dict to the cart's items list.
    qty has a safe immutable default of 1.
    """
    cart["items"].append({
        "name": name,
        "price": price,
        "qty": qty,
    })
    print(f"  Added {qty}x {name} (₹{price} each) to {cart['owner']}'s cart")


def update_price(price_tuple, new_price):
    """
    Attempts to modify a tuple element.
    This will RAISE a TypeError because tuples are IMMUTABLE.
    """
    # Tuples are immutable — their elements cannot be changed after creation.
    # Under the hood, tuples are stored in a fixed-size block of memory.
    # Python deliberately prevents assignment to tuple indices to guarantee
    # data integrity: once created, the data never changes.
    try:
        price_tuple[0] = new_price
    except TypeError as e:
        print(f"  TypeError: {e}")
        print("  Reason: Tuples are immutable — you cannot change their elements.")


def calculate_total(cart):
    """
    Loops over all items, sums price * qty, applies the
    discount percentage, and returns the final total.
    """
    subtotal = 0
    for item in cart["items"]:
        subtotal += item["price"] * item["qty"]

    discount_amount = subtotal * (cart["discount"] / 100)
    final_total = subtotal - discount_amount
    return final_total


# --- Demonstrate with two different customers ---

# Customer 1
print("--- Customer 1: Adib ---")
cart1 = create_cart("Adib", discount=10)
add_to_cart(cart1, "Notebook", 120.0, qty=3)
add_to_cart(cart1, "Pen", 15.0, qty=5)
total1 = calculate_total(cart1)
print(f"  Final Total (after {cart1['discount']}% discount): ₹{total1}\n")

# Customer 2
print("--- Customer 2: Riya ---")
cart2 = create_cart("Riya")  # discount defaults to 0 — safe
add_to_cart(cart2, "Eraser", 10.0)
add_to_cart(cart2, "Ruler", 25.0, qty=2)
total2 = calculate_total(cart2)
print(f"  Final Total (after {cart2['discount']}% discount): ₹{total2}\n")

# Prove the carts are independent
print("--- Independence Check ---")
print(f"  Adib's cart items:  {[i['name'] for i in cart1['items']]}")
print(f"  Riya's cart items:  {[i['name'] for i in cart2['items']]}")
print("  Carts are independent ✓\n")

# Demonstrate tuple immutability
print("--- Tuple Immutability Demo ---")
prices = (100, 200, 300)
print(f"  Original tuple: {prices}")
update_price(prices, 999)
print(f"  Tuple after attempt: {prices}  (unchanged)\n")


# ============================================================
# Discussion Points (as comments)
# ============================================================

# 1. Why is discount=0 safe but cart=[] dangerous?
#
#    discount=0 is an int, which is IMMUTABLE. Every time the function runs,
#    discount is just a reference to the integer 0. You can never change 0
#    itself — you can only rebind the variable to a new int. So there is no
#    shared state between calls.
#
#    cart=[] is a LIST, which is MUTABLE. The default list is created once
#    at function definition time. Every call that uses the default shares
#    that exact same list object. If one call appends to it, the next call
#    sees the appended data — causing a sneaky, persistent bug.

# 2. What is the difference between rebinding and mutating?
#
#    REBINDING means making a variable point to a completely new object:
#        x = 10
#        x = 20       # x now refers to a NEW int object; 10 is untouched
#
#    MUTATING means changing the internal state of an existing object
#    without creating a new one:
#        my_list = [1, 2, 3]
#        my_list.append(4)   # the SAME list object now has 4 elements
#
#    Immutable types (int, str, tuple) can only be rebound, never mutated.
#    Mutable types (list, dict, set) can be both rebound and mutated.

# 3. Which of these are mutable? — list, tuple, dict, set, str, int
#
#    Mutable:   list, dict, set
#    Immutable: tuple, str, int

# 4. When you pass a list into a function and modify it,
#    do changes reflect outside? Why?
#
#    YES. Python uses "pass by object reference." When you pass a list,
#    the function receives a reference (pointer) to the SAME list object
#    in memory — not a copy. So any in-place mutations (append, pop,
#    item assignment) inside the function modify the original list that
#    the caller still holds a reference to.
#
#    Example:
#        def add(lst):
#            lst.append(99)
#
#        nums = [1, 2, 3]
#        add(nums)
#        print(nums)  # [1, 2, 3, 99]  ← change is visible outside!
