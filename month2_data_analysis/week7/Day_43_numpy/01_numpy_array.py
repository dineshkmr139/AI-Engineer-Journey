import numpy as np

arr1 = np.array([10, 20, 30, 40])
print(arr1)
print(type(arr1))

arr2 = np.array([
    [1,2,3,4],
    [5,6,7,8]
])

print(arr2)
print(arr1.ndim)
print(arr2.ndim)
print(arr2.shape)
print((arr2.size))

print("no. of the element : ",arr2.size)
print("data type of array : ",arr2.dtype)

arr3 = np.zeros(5)
print(arr3)
arr4 = np.ones(5)
print(arr4)
arr5 = np.arange(2,16,3)
print(arr5)
#linspace equal interval create karta hai.
arr6 = np.linspace(0,10,5)
print(arr6)
