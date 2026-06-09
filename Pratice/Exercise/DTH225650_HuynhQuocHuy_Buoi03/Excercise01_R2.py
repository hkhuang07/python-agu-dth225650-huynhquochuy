def main():
    list_store_number=[]
    done = False
    while not done:
        num = int(input("Enter the a number, Exit with 0: "))
        if num != 0:
            list_store_number.append(num)
        else:
            done = True
    sorted_list = sorted(list_store_number, key=int, reverse=True)
    print(list_store_number)
main()