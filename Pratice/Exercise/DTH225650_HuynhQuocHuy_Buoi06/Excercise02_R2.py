import numpy as np 
x = [0,1,2,3,4,5]
print("Original array: ")
print(x)

r1 = np.mean(x)
r2 = np.average(x)
assert np.allclose(r1,r2)
print("Mean: ",r1," Avergare: ",r2)

r1 = np.std(x)
r2 = np.sqrt(np.mean((x-np.mean(x))**2))
assert np.allclose(r1,r2)
print("std: ",r1,"  Caculated: ",r2)

r1 =np.var(x)
r2 =np.mean((x-np.mean(x))**2)
assert np.allclose(r1,r2)
print("variance: ",r1," Caculated: ",r2)