def multiply_list(items):
    mul=1
    for i in items:
        mul = mul*i
    return mul
def main():
    l = [1,2,-8]
    print(multiply_list(l))
main()