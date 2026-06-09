def ChangeToMeter(s):
    m = s*1000
    return m

def main():
    space = int(input("Enter Space(km): "))
    m = ChangeToMeter(space)
    print(f"Changed: {m} meter")
main()