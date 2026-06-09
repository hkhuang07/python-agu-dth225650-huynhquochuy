import numpy as np
import matplotlib.pyplot as plt

x= np.linspace(0,5,11)
y= x**2
plt.plot(x,y,'r') #r is red color
plt.xlabel('x Axis Title Here')
plt.ylabel('y Axis Title Here')
plt.title('String title here')
plt.savefig('./Project_Learning/DTH225650_HuynhQuocHuy_Buoi09/Graph01')