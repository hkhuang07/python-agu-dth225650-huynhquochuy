from heapq import nlargest
def Largest(d):
    listValue = []
    listLargest = []
    listKeyLargest = []
    for key in d:
        listValue.append(d[key])
    listLargest = nlargest(3,listValue)

    
    for x in listLargest:
        for key in d:
            if x == d[key] and key not in listKeyLargest:
                listKeyLargest.append(key)
    return listKeyLargest
        
def main():
    my_dict = {'a':500, 'b':5874, 'c': 560,'d':400, 'e':5874, 'f': 20}
    new_dict = Largest(my_dict)
    print(new_dict)
main()