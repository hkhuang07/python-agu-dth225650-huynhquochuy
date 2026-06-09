import numpy as np
x1 = np.array(['Python','PHP'], dtype=str)
x2 = np.array(['Java','C++'], dtype=str )
print("Array1: ")
print(x1)
print("Array2: ")
print(x2)

new_array = np.char.add(x1,x2)
print("New Array: ")
print(new_array)

