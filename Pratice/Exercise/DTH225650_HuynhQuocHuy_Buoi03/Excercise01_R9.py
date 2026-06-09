def sum_list(items):
    sum_numbers = 0
    for x in items:
        sum_numbers += x
    return sum_numbers
def main():
    print(sum_list([-7,0,7,34,34,26,2,-8]))
main()