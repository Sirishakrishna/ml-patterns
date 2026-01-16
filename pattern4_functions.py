# Pattern 4: Functions and return values

def sum_numbers(a, b):
    return a + b

result = sum_numbers(3, 4)
print("Sum:", result)

def product_type(price):
    if price > 40:
        return "Premium"
    else:
        return "Standard"

print("Product type:", product_type(55))
