l1 = [3,4,5]
l2 = []
for i in l1:
    l2.append(i*2)
print(l2)
print("----------------")

new_l2 = list(map(lambda x: x*2,l1))
print(new_l2)
print("----------------")

# [6,7,8] mỗi giá trị x trong list y = 2x^3 + 3x -1
m_list = [6,7,8]
new_list = list(map(lambda x: 2*x**3 + 3*x -1,m_list))
print(new_list)
print("----------------")

#filter
l3 = ['a','bc',1,2,3,[1,2,10],1.5,2.5,"hello"]
l3_new = list(filter(lambda x: isinstance(x,str),l3))
print(l3_new)