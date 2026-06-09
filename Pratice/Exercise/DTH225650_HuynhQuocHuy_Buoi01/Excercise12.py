def Compute(x,y):
     #x^2
    x = x*x
    #|y|
    if(y<0):
        y=y*(-1)
    else:
        y=y
    
    if(x>y):
        print(x)
    else:
        print(y)

def main():
    x = int(input("Enter x: "))
    y = int(input("Enter y: "))
    Compute(x,y)
main()