from random import sample
import matplotlib.pyplot as plt

data = sample(range(1,1000),100)
plt.hist(data)
plt.savefig('./Project_Learning/DTH225650_HuynhQuocHuy_Buoi09/Graph02')