def SaveMoney(input):
    out =int(input/10)
    return out

def main():
    inPut = int(input("Enter An's Money: "))
    outPut = SaveMoney(inPut)
    print(f"An's Save Money: {outPut}")
main()