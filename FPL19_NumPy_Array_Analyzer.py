
import numpy as np

# Read the number of elements
n = int(input())

# Read n integers
numbers = list(map(int, input().split()))

# Create a NumPy array
arr = np.array(numbers)

# Display maximum and minimum
print("Maximum:", np.max(arr))
print("Minimum:", np.min(arr))

# Display mean with exactly two decimal places
print("Mean:", format(np.mean(arr), ".2f"))

# Display elements at indices 1, 3, 5, ...
print("Elements at indices 1, 3, 5, ...:", arr[1::2])

# Add 5 to every element using vectorization
result = arr + 5

# Display the resulting array
print("Array after adding 5:", result)
