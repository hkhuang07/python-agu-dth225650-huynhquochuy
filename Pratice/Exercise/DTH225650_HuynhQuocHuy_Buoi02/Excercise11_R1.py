def last(n): return n[-1]

def first(n): return n[0]

def sort_list_last(tuples):
    return sorted(tuples,key=last)

def sort_list_first(tuples):
    return sorted(tuples,key=first)

def main():
    print(sort_list_last([(2,5),(1,2),(4,4),(2,3),(2,1)]))
    print(sort_list_first([(2,5),(1,2),(4,4),(2,3),(2,1)]))

main()