def AddDictionary(d):
    add_d = {}
    i=10
    count =0
    for x in d:
        count+=1
        add_d[x] = i
        i+=10
    add_d[count+1]=i
    return add_d

def main():
    d={
         0:10,
         1:20,
      }
    d1 = AddDictionary(d)
    print(d)
    print(d1)
main()
