def rectangle(length: float , width: float) ->tuple:
    if(length>1 and width>1):
        perimeter = (length + width)*2
        area = length * width
        return perimeter,area
    return -1,-1

def main():
    length = float(input("Length: "))
    width = float(input("Width: "))
    per,area = rectangle(length,width)
    print(f"Perimeter: {per}, Area: {area}")
main()