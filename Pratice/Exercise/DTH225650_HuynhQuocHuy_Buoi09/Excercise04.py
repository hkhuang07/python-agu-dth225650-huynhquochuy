import numpy as np
import matplotlib.pyplot as plt

x=np.arange(0,100)
y=x*2
z=x**2
#x= np.linspace(0,5,11)
#y= x**2

plt.plot(x,y,'b') #r is blue color
plt.xlabel('x Axis Title Here')
plt.ylabel('y Axis Title Here')
plt.title('String title here')

plt.savefig('./Project_Learning/DTH225650_HuynhQuocHuy_Buoi09/Graph04')