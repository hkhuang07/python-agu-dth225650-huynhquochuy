def FindMax(d):
    max = 0
    for key in d:
        if d[key] > max:
            max = d[key]
            position = key
    return position 

def FindMin(d):
    key_max = FindMax(d)
    min = d[key_max] 
    for key in d:
        if d[key] < min:
            min = d[key]
            position = key
    return position

def main():
    my_dict = {'x':500, 'y':5874, 'z':560}
    key_max =  FindMax(my_dict)
    key_min =  FindMin(my_dict)
    print('Maximum Value: ',my_dict[key_max])
    print('Milimum Value: ',my_dict[key_min])
    
main()