# Pattern 3: Looping over dataset

dataset = [
    {"price": 20, "units": 100},
    {"price": 50, "units": 40},
    {"price": 30, "units": 70}
]

print("Prices in dataset:")
for record in dataset:
    print(record["price"])

print("\nPremium flag:")
for record in dataset:
    if record["price"] > 40:
        print(1)
    else:
        print(0)
