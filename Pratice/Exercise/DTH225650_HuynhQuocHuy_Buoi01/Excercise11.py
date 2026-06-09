def comp_area(width, length)->float:
    area = width * length
    return area

def main():
    width = float(input("Please enter the width of the room: "))
    length = float(input("Please enter the length of the room: "))
    area = comp_area(width, length)
    print("The area of the room is {}".format(area))
    
main()