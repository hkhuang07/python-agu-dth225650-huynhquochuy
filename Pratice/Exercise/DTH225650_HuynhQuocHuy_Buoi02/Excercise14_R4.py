from heapq import nlargest
from heapq import nsmallest
def Largest(d):
    list_value=[]
    list_to_print=[]
    for key in d:
        list_value.append(d[key])
    list_largest=nlargest(3,list_value)
    tmp=0
    for key in d:
        for j in list_largest:
            if d[key] == j and d[key]!=tmp:
                list_to_print.append(key)
                tmp=d[key]
    return list_to_print

def Smallest(d):
    list_value=[]
    list_to_print=[]
    for key in d:
        list_value.append(d[key])
    list_largest=nsmallest(3,list_value)
    tmp=0
    for key in d:
        for j in list_largest:
            if d[key] == j and d[key]!=tmp:
                list_to_print.append(key)
                tmp=d[key]
    return list_to_print


def main():
    my_dict = {
                'a':500, 'b':5874, 'c':560, 'd':400, 'e':5874, 'f':20
              }
    print(Largest(my_dict))
    print(Smallest(my_dict))
main()

