# Pattern 1: Containers
# Goal: Understand how data is grouped in memory

# Tuple: fixed, ordered
store_tuple = (101, "Hyderabad", 45)
print(store_tuple)
print(store_tuple[1])  # access by index

# List: ordered, mutable
products = ["A", "B", "C"]
products.append("D")
products.remove("B")
print(products)

# Dictionary: key-value mapping
store_dict = {
    "store_id": 101,
    "city": "Hyderabad",
    "product_count": 45
}
print(store_dict)
print(store_dict["city"])

