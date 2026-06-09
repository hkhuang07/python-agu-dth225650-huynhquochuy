s = "hello world, welcome to Python"

kw = input("Enter character: ")
rs = s.find(kw)
if(rs == -1):
    print("Can't found")
else:
    print("Start alocation: ",rs)

