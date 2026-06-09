def MaximumValue(d):
    max = 0
    position=0
    for key in d:
        if d[key] > max:
            max = d[key]
            position = key
    return position 
def MinimumValue(d):
    min = 10000
    position = 0
    for key in d:
        if d[key] < min:
            min = d[key]
            position = key
    return position 

        
def main():
    my_dict = {'x':500,  'y':5874,  'z':560}
    key_max = MaximumValue(my_dict)
    key_min = MinimumValue(my_dict)

    print("Maximum Value: ",my_dict[key_max])
    print("Minimum Value: ",my_dict[key_min])
main()