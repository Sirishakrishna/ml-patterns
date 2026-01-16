# Pattern 5: Multiple return values (VERY IMPORTANT)

def get_sum_and_average(numbers):
    total = sum(numbers)
    average = total / len(numbers)
    return total, average

total_sum, avg_value = get_sum_and_average([10, 20, 30, 40])

print("Total:", total_sum)
print("Average:", avg_value)

# ML mapping example
def split_data_dummy():
    X_train = [1, 2, 3]
    X_test = [4]
    y_train = [0, 1, 1]
    y_test = [0]
    return X_train, X_test, y_train, y_test

X_train, X_test, y_train, y_test = split_data_dummy()
print("\nSplit output:", X_train, X_test, y_train, y_test)
