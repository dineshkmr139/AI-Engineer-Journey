import numpy as np

numbers = [1,2,3,4]

result = []
print(type(result))
for n in numbers:
    result.append(n * 2)

print(result)   

arr = np.array([1,2,3,4])

print(arr * 2)

## useful functions
print(arr.min())
print(arr.max())
print(arr.sum())
print(arr.mean())
