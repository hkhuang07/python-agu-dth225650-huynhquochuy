# n! =?
def factorial(n=0):
    t = 1
    if(n<0):
        raise Exception("Error!")
    for i in range (1,n+1):
        t=t*i
    return t
def factorialRecursion(n=0):
    if(n<0):
        raise Exception("Error")
    elif (n==0):
        return 1
    else:
        return n*factorialRecursion(n-1)
def main():
    n = int(input("Enter n: "))
    f = factorial(n)
    r = factorialRecursion(n)
    print(f"N! = {f},{r}")
main()
