def NhapN():
    n = int(input("Enter n: "))
    return n
def IsSoNguyenTo(k):
    if k <= 1:
        return False
    for i in range (2,k):
        if k%i == 0:
            return False
    return True    
def main():
    var = NhapN()
    if(IsSoNguyenTo(var)):
        print("{0} là số nguyên tố" .format(var))
    else:
        print(f"{var} không là số nguyên tố")
main()