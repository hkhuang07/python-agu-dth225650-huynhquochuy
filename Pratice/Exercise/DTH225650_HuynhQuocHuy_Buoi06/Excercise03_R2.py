import numpy as np
x = np.array(['Python','PHP','Java','C++'], dtype=str)
print("Original Array: ")
print(x)

capitalized_case = np.char.capitalize(x)
lowered_case = np.char.lower(x)
uppered_case = np.char.upper(x)
swapcased_case = np.char.swapcase(x)
titlecased_case = np.char.title(x)

print("\nCapitalized: ",capitalized_case)
print("Lowered: ",lowered_case)
print("Uppered: ",uppered_case)
print("Swapcased: ",swapcased_case)
print("Titlecased: ",titlecased_case)