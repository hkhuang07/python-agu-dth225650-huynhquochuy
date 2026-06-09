import numpy as np
import matplotlib.pyplot as plt

x=np.arange(0,100)
y=x*2
z=x**2
fig=plt.figure
plt.xlabel("X Axis Title Here")
plt.ylabel("Y Axis Title Here")
plt.title("String Title Here")
plt.plot(x,y,'b')

plt.savefig('./Project_Learning/DTH225650_HuynhQuocHuy_Buoi09/Graph05')