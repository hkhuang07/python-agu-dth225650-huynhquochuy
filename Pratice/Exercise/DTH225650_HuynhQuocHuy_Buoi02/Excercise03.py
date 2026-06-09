def main():
    l1=[]
    for i in range (2000,3201):
        if(i%7==0 and i%5!=0):
            l1.append(i)
    s = str(l1)
    print(s,sep=",",end=".")
main()