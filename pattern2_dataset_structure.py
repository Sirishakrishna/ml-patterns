# Pattern 2: Dataset structure (list of dictionaries)

# Example 1: Students dataset
students = [
    {"id": 101, "score": 85},
    {"id": 102, "score": 90},
    {"id": 103, "score": 78}
]

print("Students dataset:")
print(students)

# Example 2: Store dataset
stores = [
    {"store_id": 1, "city": "Hyderabad"},
    {"store_id": 2, "city": "Bangalore"}
]

print("\nStores dataset:")
print(stores)

# Example 3: ML-style dataset
dataset = [
    {"features": [10, 20, 30], "label": 1},
    {"features": [5, 15, 25], "label": 0}
]

print("\nML dataset:")
print(dataset)
