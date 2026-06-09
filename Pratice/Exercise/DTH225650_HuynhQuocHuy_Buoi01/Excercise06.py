def lowCase(c):
    upalphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lowalphabet = "abcdefghijklmnopqrstuvwxyz"
    for i in range (0,25):
        if c == upalphabet[i]:
            l = lowalphabet[i]
    return l

def main():
    c = str(input("Enter upcase character: "))
    lowcase = lowCase(c)
    print(f"Lowcase of {c} is {lowcase}")
main()

