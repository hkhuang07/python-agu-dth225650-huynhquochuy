def IsDigit(input):
    for i in input:
        if(i.isdigit() == False):
            return False
    return True           
def main():
    inPut = str(input("Enter string: "))
    if IsDigit(inPut) == True:
        print("True")
    else: 
        print("False")  
main()