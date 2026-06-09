def smallest_num_in_list(list):
    small = list[0]
    for i in list:
        if i < small:
            small=i
    return small

def main():
    print(smallest_num_in_list([1,2,-8,0]))
main()