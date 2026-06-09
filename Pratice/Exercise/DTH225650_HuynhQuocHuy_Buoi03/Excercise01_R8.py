def smallest_num_in_list(list):
    min = list[0]
    for a in list:
        if a<min:
            min = a
    return min
def max_num_in_list(list):
    max=list[0]
    for a in list:
        if a>max:
            max=a
    return max

def main():
    L = [-1,10,3,-9,90]
    min = smallest_num_in_list(L)
    max = max_num_in_list(L)

    print(max_num_in_list([1,2,-8,0]))
    print(smallest_num_in_list([1,2,-8,0]))
main()