import numpy as np
x = np.array(['python excercise','PHP','Java','C++'], dtype=str)
print("Original Array: ")
print(x)

rstripped_char = np.char.rstrip(x)
print("\nRemove the trailing Whitespaces: ",rstripped_char)