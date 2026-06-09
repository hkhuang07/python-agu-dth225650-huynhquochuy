def main():
    l = []
    t = ()
    
    l = list(map(str,(input("Enter string of number: ")).split(",")))
    t = tuple(map(lambda x: x,l))

    print(l)
    print(t)
main()

        