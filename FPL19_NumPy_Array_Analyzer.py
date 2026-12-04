import numpy as np

# Read the number of elements and the integers
n = int(input())
numbers = list(map(int, input().split()))

# Create a NumPy array
arr = np.array(numbers)

# Display maximum, minimum, and mean
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))
print("Mean: {:.2f}".format(np.mean(arr)))

# Display elements at indices 1, 3, 5, ...
print("Elements at indices 1, 3, 5:", arr[1::2])

# Add 5 to every element using a vectorized operation
result = arr + 5
print("Array after adding 5:", result)
