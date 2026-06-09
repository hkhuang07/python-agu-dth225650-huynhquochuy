def Compute(c)->float:
    if(isinstance(c,int)):
        f = float((c*9/5)+32)
    return f

def main():
    c = int(input("Enter C degree: ")) 
    f = Compute(c)
    print("F degree: {}".format(f))
main()