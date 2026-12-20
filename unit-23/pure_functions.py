
# Demonstrating Pure and Impure Functions

# Global variable for tracking total discounts.
running_total = 0


# Pure function: calculates the final price without changing
# any global variable or causing side effects.
def pure_discount(price, discount):
    final_price = price - (price * discount / 100)
    return final_price


# Impure function: calculates the final price and also updates
# the global running_total variable.
def impure_discount(price, discount):
    global running_total
    final_price = price - (price * discount / 100)
    running_total += price - final_price
    return final_price


# Calling the pure function several times.
print("PURE FUNCTION")
print("Final price:", pure_discount(1000, 10))
print("Final price:", pure_discount(2000, 20))
print("Final price:", pure_discount(1500, 15))


# Calling the impure function several times.
print("\nIMPURE FUNCTION")
print("Final price:", impure_discount(1000, 10))
print("Final price:", impure_discount(2000, 20))
print("Final price:", impure_discount(1500, 15))

print("Total discounts accumulated:", running_total)


# Difference observed:
# The pure function only calculates and returns the final price.
# It does not change any variable outside the function.
# The impure function calculates the final price and also modifies
# the global running_total variable on every function call.

