def CreateDictionary():
    d={}
    for i in range (1,16):
        key = i
        d[key] = i*i
    return  d

def main():
    d = CreateDictionary()
    print(d)
main()