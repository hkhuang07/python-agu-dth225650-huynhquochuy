def multiply_list(items):
    tot = 1
    for x in items:
        tot *= x
    return tot
def main():
    print(multiply_list([1,2,-8]))
main()