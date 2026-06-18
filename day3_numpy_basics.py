import numpy as np

arr = np.random.randint(1, 100, size=(5,5))

print("Original Array:")
print(arr)

row_mean = np.mean(arr, axis=1)
column_mean = np.mean(arr, axis=0)

print("\nRow-wise Mean:")
print(row_mean)

print("\nColumn-wise Mean:")
print(column_mean)

arr = np.array([10, 20, 30])

normalized = (arr - arr.min()) / (arr.max() - arr.min())

print(normalized)

arr = np.array([10, -5, 20, -8, 15])

new_arr = np.where(arr < 0, 0, arr)

print(new_arr)

arr = np.arange(1, 21)

print(arr)

arr = np.arange(1, 21)

even_index_elements = arr[::2]

print(even_index_elements)

import numpy as np

arr = np.array([
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
])

print("Array:")
print(arr)

print("Sum =", np.sum(arr))
print("Mean =", np.mean(arr))
print("Standard Deviation =", np.std(arr))

import numpy as np

arr = np.arange(1, 13)

print("Original:")
print(arr)

reshaped = arr.reshape(3, 4)

print("Reshaped:")
print(reshaped)

import numpy as np

arr = np.array([
    [1, 2, 3],
    [4, 5, 6]
])

print(arr + 10)

vector = np.array([10, 20, 30])

print(arr + vector)

import numpy as np

a = np.array([1, 2, 3, 4])
b = np.array([5, 6, 7, 8])

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)

import numpy as np

scores = np.array([45, 72, 88, 35, 91, 60])

flags = np.where(scores > 70,
                 "Above Threshold",
                 "Below Threshold")

print(flags)

import numpy as np

arr = np.array([
    [10, 25, 5],
    [40, 18, 60],
    [7, 55, 12]
])

print("Maximum Value:", np.max(arr))
print("Minimum Value:", np.min(arr))

print("Maximum Position:",
      np.unravel_index(np.argmax(arr), arr.shape))

print("Minimum Position:",
      np.unravel_index(np.argmin(arr), arr.shape))