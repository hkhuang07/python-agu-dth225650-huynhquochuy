def max_num_in_list(list):
    max=0
    for i in list:
        if i>max:
            max = i
    return max

def main():
    print(max_num_in_list([1,2,-8,3]))
main()