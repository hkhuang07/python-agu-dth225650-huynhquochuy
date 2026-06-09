import numpy as np
import matplotlib.pyplot as plt
data=[np.random.normal(0,std,100) for std in range(1,4)]
#rectangular box plot
plt.boxplot(data,vert=True, patch_artist=True)
plt.savefig('./Project_Learning/DTH225650_HuynhQuocHuy_Buoi09/Graph03')